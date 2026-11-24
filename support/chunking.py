"""Chunking by heading, as an Agno chunking strategy. Provided.

Agno's own MarkdownChunking needs a large extra package. This one is enough
for the store's pages: one chunk per heading, with the page title in front
of every chunk, so a chunk still says which page it is from.
"""

from agno.knowledge.chunking.strategy import ChunkingStrategy
from agno.knowledge.document import Document


class HeadingChunking(ChunkingStrategy):
    def chunk(self, document: Document) -> list[Document]:
        parts, lines = [], []
        for line in document.content.splitlines():
            if line.startswith("#") and "".join(lines).strip():
                parts.append("\n".join(lines).strip())
                lines = []
            lines.append(line)
        parts.append("\n".join(lines).strip())
        title = parts[0].splitlines()[0].lstrip("# ") if parts[0].startswith("# ") else ""
        chunks = []
        for n, part in enumerate(parts, start=1):
            if n > 1 and title:
                part = f"{title}\n\n{part}"
            chunks.append(Document(id=self._generate_chunk_id(document, n, part), name=document.name,
                                   meta_data={**document.meta_data, "chunk": n}, content=part))
        return chunks
