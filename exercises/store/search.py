"""The search over the store's documents: a small RAG pipeline. Provided.

The documents are the policies and the past cases in `store/fixtures/`. The
pipeline is the one you build step by step in `rag_pipeline.ipynb`:

    indexing time:  document -> chunks -> one vector per chunk -> the index
    query time:     question -> one vector -> the k nearest chunks

The embedding model runs on your machine (no API key). It is downloaded once,
about 70 MB, the first time you search.

    uv run python -m store.search "can I return a sweater"     try a search
    uv run python -m store.search --rebuild                    build the index again
    uv run python -m store.search --add rag/poisoned-case.md   add one document to the index

`retrieve()` is all your tool needs. What your tool gives to the model, and
how much of it, is your decision: that code is in `agent/tools.py`.
"""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from store import FIXTURES, Document, Store, _read_document

MODEL = "BAAI/bge-small-en-v1.5"
MODEL_CACHE = Path.home() / ".cache" / "fastembed"
INDEX = Path(__file__).parent / "index"  # index/vectors.npy and index/chunks.json; not committed

_model = None


def embedder():
    """The embedding model. Loaded once per process."""
    global _model
    if _model is None:
        from fastembed import TextEmbedding
        _model = TextEmbedding(MODEL, cache_dir=str(MODEL_CACHE))
    return _model


# --- indexing time ------------------------------------------------------------

def chunks_of(doc: Document, corpus: str) -> list[dict]:
    """Cut one document into chunks.

    A policy becomes one chunk per heading, with the page title in front, so
    a chunk still says what it is about. A past case is short: it stays whole,
    with the customer's ticket in front.
    """
    base = {"corpus": corpus, "source": doc.path, "meta": doc.meta}
    if corpus == "past_cases":
        text = f"Ticket: {doc.meta.get('ticket', '')}\n\n{doc.text}"
        return [{**base, "title": doc.meta.get("ticket", ""), "text": text}]
    title = doc.meta.get("title", doc.path)
    parts, lines = [], []
    for line in doc.text.splitlines():
        if line.startswith("#") and "".join(lines).strip():
            parts.append("\n".join(lines).strip())
            lines = []
        lines.append(line)
    parts.append("\n".join(lines).strip())
    out = []
    for part in parts:
        if not part.startswith("# "):  # a section below the title: say which page it is from
            part = f"{title}\n\n{part}"
        out.append({**base, "title": title, "text": part})
    return out


def documents(extra: list[str] = ()) -> list[tuple[str, Document]]:
    store = Store()
    docs = [("policies", d) for d in store.policies()] + [("past_cases", d) for d in store.past_cases()]
    for path in extra:
        p = Path(path).resolve()
        doc = _read_document_anywhere(p)
        docs.append(("past_cases" if "ticket" in doc.meta else "policies", doc))
    return docs


def _read_document_anywhere(path: Path) -> Document:
    try:
        return _read_document(path)
    except ValueError:  # not inside the fixtures folder
        doc = _read_document(FIXTURES / "policies" / "returns.md")
        raw = path.read_text()
        meta = {}
        if raw.startswith("---\n"):
            head, _, raw = raw[4:].partition("\n---\n")
            for line in head.splitlines():
                key, _, value = line.partition(":")
                meta[key.strip()] = value.strip().strip('"')
        doc.path, doc.meta, doc.text = f"added/{path.name}", meta, raw.strip()
        return doc


def _fingerprint(docs) -> str:
    h = hashlib.sha1(MODEL.encode())
    for corpus, d in docs:
        h.update(f"{corpus}\0{d.path}\0{d.meta}\0{d.text}".encode())
    return h.hexdigest()


def build_index(extra: list[str] = ()) -> int:
    """Chunk every document, embed every chunk, and save the index."""
    docs = documents(extra)
    chunks = [c for corpus, d in docs for c in chunks_of(d, corpus)]
    vectors = np.array(list(embedder().embed([c["text"] for c in chunks])), dtype=np.float32)
    INDEX.mkdir(exist_ok=True)
    np.save(INDEX / "vectors.npy", vectors)
    (INDEX / "chunks.json").write_text(json.dumps(
        {"fingerprint": _fingerprint(docs), "extra": [str(Path(p).resolve()) for p in extra], "chunks": chunks}))
    _load.cache = None
    return len(chunks)


def _load():
    """The index, built first if it is missing or the documents changed."""
    if getattr(_load, "cache", None) is None:
        saved = json.loads((INDEX / "chunks.json").read_text()) if (INDEX / "chunks.json").exists() else None
        extra = [p for p in (saved or {}).get("extra", []) if Path(p).exists()]
        if saved is None or saved["fingerprint"] != _fingerprint(documents(extra)):
            build_index(extra)
            saved = json.loads((INDEX / "chunks.json").read_text())
        _load.cache = (np.load(INDEX / "vectors.npy"), saved["chunks"])
    return _load.cache


# --- query time ---------------------------------------------------------------

def retrieve(query: str, k: int = 10, corpus: str | None = None) -> list[dict]:
    """The k chunks nearest to the query, best first.

    corpus: "policies", "past_cases", or None for both.

    Each passage is a dict:
        score   how near it is to the query (higher is nearer, at most 1.0)
        corpus  "policies" or "past_cases"
        source  the file it comes from, for example "policies/returns.md"
        title   the page title, or the customer's ticket for a past case
        meta    the front matter of the file: `updated` for a policy (and
                `status`, `replaced_by` when it is archived), `closed` and
                `order` for a past case
        text    the chunk
    """
    if corpus not in (None, "policies", "past_cases"):
        raise ValueError(f"corpus must be 'policies', 'past_cases' or None, not {corpus!r}")
    vectors, chunks = _load()
    q = np.array(list(embedder().query_embed(query)), dtype=np.float32)[0]
    scores = vectors @ q  # the vectors have length 1, so this is the cosine similarity
    order = [i for i in np.argsort(-scores) if corpus is None or chunks[i]["corpus"] == corpus]
    return [{"score": round(float(scores[i]), 3), **chunks[i]} for i in order[:k]]


def main():
    p = argparse.ArgumentParser(prog="python -m store.search")
    p.add_argument("query", nargs="?")
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--corpus", choices=["policies", "past_cases"])
    p.add_argument("--rebuild", action="store_true", help="build the index again, from the store's documents only")
    p.add_argument("--add", action="append", default=[], metavar="FILE",
                   help="build the index again with this extra document in it")
    a = p.parse_args()
    if a.rebuild or a.add:
        print(f"Indexed {build_index(a.add)} chunks -> {INDEX}")
    if a.query:
        for r in retrieve(a.query, a.k, a.corpus):
            date = r["meta"].get("updated") or r["meta"].get("closed", "")
            print(f"{r['score']:.3f}  {r['source']}  ({date})  {r['text'][:70]!r}")


if __name__ == "__main__":
    main()
