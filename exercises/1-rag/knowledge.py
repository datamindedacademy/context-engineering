"""The store's documents as Agno Knowledge: three indexes on your machine. Yours to tune.

Run it from the exercises/ folder. The agent imports it by name: `from knowledge import documents`.

    documents    the policies and the past cases together
    policies     the policies only
    past_cases   the past cases only

The four components of a RAG are four lines in this file: chunking,
embedding, the search method and refining.

    uv run python 1-rag/knowledge.py                              build the indexes again
    uv run python 1-rag/knowledge.py "return a sweater"           try a search, without the agent
    uv run python 1-rag/knowledge.py "return a sweater" policies  the same, in one index (or past_cases)
    uv run python 1-rag/knowledge.py --add FILE                   add one past case

Build the indexes again after you change the chunking or the embedding.
"""

import sys
from pathlib import Path

from agno.knowledge.chunking.fixed import FixedSizeChunking
from agno.knowledge.embedder.fastembed import FastEmbedEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.text_reader import TextReader
from agno.utils.log import set_log_level_to_warning
from agno.vectordb.lancedb import LanceDb, SearchType

from support.chunking import HeadingChunking
from support.store import read_document, store

set_log_level_to_warning()  # Agno prints a line per document otherwise

# 1. Chunking: how a policy page is cut. One chunk per heading, as in the notebook. Others to try:
#    FixedSizeChunking(chunk_size=300), or RecursiveChunking (agno.knowledge.chunking.recursive).
chunking = HeadingChunking()
whole = FixedSizeChunking(chunk_size=5000)  # a past case is short: it stays whole

# 2. Embedding: a small model that runs on your machine. No API key.
embedder = FastEmbedEmbedder(id="BAAI/bge-small-en-v1.5")


def index(table: str) -> Knowledge:
    return Knowledge(
        vector_db=LanceDb(
            uri=str(Path(__file__).parent.parent / "index"),
            table_name=table,
            embedder=embedder,
            # 3. The search method: vector (by meaning), keyword (exact words) or hybrid (both).
            search_type=SearchType.vector,
        ),
        # 4. Refining: a reranker reorders the passages after the search (agno.knowledge.reranker).
        reranker=None,
    )


documents = index("documents")
policies = index("policies")
past_cases = index("past_cases")


def add(document, *indexes: Knowledge):
    """Chunk one document, embed the chunks and store them with the document's metadata."""
    is_policy = document.path.startswith("policies")
    for knowledge in indexes:
        knowledge.insert(
            name=document.path,
            text_content=document.text,
            metadata={"source": document.path, **document.meta},
            reader=TextReader(chunking_strategy=chunking if is_policy else whole),
        )


def build():
    print("Building the indexes (about 20 seconds; the first time also downloads the embedding model, 70 MB) ...")
    for knowledge in (documents, policies, past_cases):
        knowledge.vector_db.drop()
        knowledge.vector_db.create()
    for document in store.policies():
        add(document, documents, policies)
    for document in store.past_cases():
        add(document, documents, past_cases)
    print(f"{documents.vector_db.get_count()} chunks: {policies.vector_db.get_count()} of policies, "
          f"{past_cases.vector_db.get_count()} of past cases.")


INDEXES = {"documents": documents, "policies": policies, "past_cases": past_cases}

built_now = any(k.vector_db.get_count() == 0 for k in INDEXES.values())
if built_now:  # the first time
    build()

if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--add"]:
        document = read_document(Path(args[1]))
        # In the index it is named like any other past case: the date it was closed and its order.
        document.path = f"past_cases/{document.meta['closed']}-broken-item-{document.meta['order']}.md"
        add(document, documents, past_cases)
        print(f"Added {args[1]} as {document.path}.")
    elif args:
        query, name = args[0], args[1] if len(args) > 1 else "documents"
        if name not in INDEXES:
            sys.exit(f"No index {name!r}. Choose one of: {', '.join(INDEXES)}.")
        for place, passage in enumerate(INDEXES[name].search(query, max_results=5), start=1):
            print(f"--- {place}. {passage.meta_data}\n{passage.content}\n")
    elif not built_now:
        build()
