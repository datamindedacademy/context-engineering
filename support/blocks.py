"""Cut a model request into blocks. Provided.

Blocks are what the viewer draws as slabs in the context window. They come
from the messages and the tool definitions the model received:

| block kind      | comes from                                         |
| --------------- | -------------------------------------------------- |
| instructions    | the system message, as one block                   |
| tool_definition | each tool in the `tools` list                      |
| ticket          | the first user message                             |
| brief           | the first user message of a subagent               |
| user            | any later user message                             |
| assistant       | what the model wrote, and the tool calls it asked  |
| tool_result     | a tool message, labelled with the tool's name      |
"""

import hashlib
import json
from functools import cache

import tiktoken


@cache
def count(text: str) -> int:
    """Tokens in OpenAI's o200k encoding, for every model: an estimate, good to compare blocks."""
    return len(tiktoken.get_encoding("o200k_base").encode(text, disallowed_special=()))


def _block(kind: str, label: str, text: str, source: str) -> dict:
    digest = hashlib.sha1(f"{kind}\0{label}\0{text}".encode()).hexdigest()[:12]
    return {"id": digest, "kind": kind, "label": label, "tokens": count(text), "text": text,
            "source": source}


def _content_text(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    # a list of content parts
    return "\n".join(p.get("text", "") for p in content if isinstance(p, dict))


def blocks_of(messages: list[dict], tools: list[dict] | None, first_user: str = "ticket") -> list[dict]:
    """Cut one request into blocks, in the order the model reads them.

    first_user is the kind of the first user message: "ticket", or "brief" for a subagent.
    """
    fixed, rest = [], []
    tool_names = {}  # tool_call_id -> tool name
    seen_user = False
    for i, m in enumerate(messages):
        role, text = m.get("role"), _content_text(m.get("content"))
        src = f"messages[{i}]"
        if role == "system":
            fixed.append(_block("instructions", "instructions", text, src))
        elif role == "user":
            kind = "user" if seen_user else first_user
            seen_user = True
            rest.append(_block(kind, kind, text, src))
        elif role == "assistant":
            calls = m.get("tool_calls") or []
            for c in calls:
                tool_names[c["id"]] = c["function"]["name"]
            shown = text
            for c in calls:
                shown += f"\n→ {c['function']['name']}({c['function']['arguments']})"
            names = ", ".join(c["function"]["name"] for c in calls)
            rest.append(_block("assistant", f"calls {names}" if calls else "writes", shown.strip(), src))
        elif role == "tool":
            name = tool_names.get(m.get("tool_call_id"), "tool")
            rest.append(_block("tool_result", name, text, src))
    for j, t in enumerate(tools or []):
        name = t.get("function", t).get("name", f"tool {j}")
        fixed.append(_block("tool_definition", name, json.dumps(t, indent=2), f"tools[{j}]"))
    # The same text twice (the same tool result read twice) gives two blocks.
    # Number the copies, so the viewer can tell the second one is new.
    seen = {}
    for b in fixed + rest:
        k = seen[b["id"]] = seen.get(b["id"], -1) + 1
        if k:
            b["id"] += f"-{k}"
    return fixed + rest
