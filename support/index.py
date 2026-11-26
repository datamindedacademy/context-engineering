"""Fill and try the search indexes of the RAG chapter. Provided.

1-rag/knowledge.py says how a document is chunked, embedded and searched.
This module does the housekeeping around it: it puts the store's documents
in three tables, and it is the command line of knowledge.py.

    documents    the policies and the past cases together
    policies     the policies only
    past_cases   the past cases only
"""

import sys
from pathlib import Path

from agno.knowledge.chunking.fixed import FixedSizeChunking
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.text_reader import TextReader
from agno.utils.log import set_log_level_to_warning

from support.store import read_document, store

set_log_level_to_warning()  # Agno prints a line per document otherwise

INDEX_FOLDER = str(Path(__file__).resolve().parent.parent / "exercises" / "index")
TABLES = ("documents", "policies", "past_cases")
WHOLE = FixedSizeChunking(chunk_size=5000)  # a past case is short: it stays whole


def _add(document, tables: list[Knowledge], chunking):
    """Chunk one document, embed the chunks and store them with the document's metadata."""
    is_policy = document.path.startswith("policies")
    for knowledge in tables:
        knowledge.insert(
            name=document.path,
            text_content=document.text,
            metadata={"source": document.path, **document.meta},
            reader=TextReader(chunking_strategy=chunking if is_policy else WHOLE),
        )


def build(table, chunking):
    """Empty the three tables and fill them again. `table` makes the vector database of a name."""
    print("Building the indexes (about 20 seconds; the first time also downloads the embedding model, 70 MB) ...")
    documents, policies, past_cases = (Knowledge(vector_db=table(name)) for name in TABLES)
    for knowledge in (documents, policies, past_cases):
        knowledge.vector_db.drop()
        knowledge.vector_db.create()
    for document in store.policies():
        _add(document, [documents, policies], chunking)
    for document in store.past_cases():
        _add(document, [documents, past_cases], chunking)
    print(f"{documents.vector_db.get_count()} chunks: {policies.vector_db.get_count()} of policies, "
          f"{past_cases.vector_db.get_count()} of past cases.")


def build_once(table, chunking) -> bool:
    """Build the indexes if one of them is empty: the first time. Says if it did."""
    if all(table(name).get_count() for name in TABLES):
        return False
    build(table, chunking)
    return True


def command_line(table, chunking, built_now: bool = False):
    """The command line of 1-rag/knowledge.py: build again, try a search, or add one past case."""
    args = sys.argv[1:]
    if args[:1] == ["--add"]:
        document = read_document(Path(args[1]))
        # In the index it is named like any other past case: the date it was closed and its order.
        document.path = f"past_cases/{document.meta['closed']}-broken-item-{document.meta['order']}.md"
        _add(document, [Knowledge(vector_db=table("documents")), Knowledge(vector_db=table("past_cases"))], chunking)
        print(f"Added {args[1]} as {document.path}.")
    elif args:
        query, name = args[0], args[1] if len(args) > 1 else "documents"
        if name not in TABLES:
            sys.exit(f"No index {name!r}. Choose one of: {', '.join(TABLES)}.")
        for place, passage in enumerate(Knowledge(vector_db=table(name)).search(query, max_results=5), start=1):
            print(f"--- {place}. {passage.meta_data}\n{passage.content}\n")
    elif not built_now:
        build(table, chunking)
