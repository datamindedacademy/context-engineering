"""The pipeline of the notebook, built with Agno."""

from agno.knowledge.embedder.fastembed import FastEmbedEmbedder
from agno.knowledge.knowledge import Knowledge  # noqa: F401  (EX 3)
from agno.vectordb.lancedb import LanceDb, SearchType

from support.chunking import HeadingChunking
from support.index import INDEX_FOLDER, build_once, command_line

chunking = HeadingChunking()  # one chunk per heading of a policy page
embedder = FastEmbedEmbedder(id="BAAI/bge-small-en-v1.5")  # runs on your machine


def table(name: str) -> LanceDb:
    """A table of vectors: "documents", "policies" or "past_cases"."""
    return LanceDb(
        uri=INDEX_FOLDER,
        table_name=name,
        embedder=embedder,
        search_type=SearchType.vector,  # also: keyword, hybrid
    )


built_now = build_once(table, chunking)  # fills the tables the first time

# TODO (EX 3): build a Knowledge over the table "documents".
documents = None

if __name__ == "__main__":
    command_line(table, chunking, built_now)
