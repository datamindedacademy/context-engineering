"""Build the viewer: one static HTML page over every trace in runs/. Provided.

    uv run python -m support.view

writes runs/view.html. Open it in a browser; it needs no server. The agent
rebuilds it after every conversation, so reload the page to see new ones.
In a codespace the browser runs on your laptop and can't open that file, so
serve() serves it at a localhost address, which VS Code forwards to the laptop.

For each model call the page draws the context window, cut into blocks by
support/blocks.py with a token count each. The same text often sits in many
calls (the instructions, the tool definitions), so the page stores each
text once.
"""

import hashlib
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

from support.blocks import blocks_of
from support.trace import RUNS

HERE = Path(__file__).resolve().parent
IN_CODESPACE = os.environ.get("CODESPACES") == "true"
PORT = 8765


def _read(path: Path) -> list[dict]:
    events = []
    for line in path.read_text().splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass  # a line cut short by a crash
    return events


def conversation(path: Path, texts: dict) -> dict | None:
    """One trace file as the page needs it: its turns, each with the viewer's events."""
    events = _read(path)
    start = next((e for e in events if e["type"] == "start"), None)
    if not start:
        return None
    turns = {}
    for e in events:
        if e["type"] == "turn":
            turns[e["turn"]] = {"message": e["message"], "reply": None, "status": "running", "actions": [],
                                "events": [{"type": "start", **start}], "t": e.get("t"), "findings": set()}
        elif e.get("turn") in turns:
            t = turns[e["turn"]]
            if e["type"] == "call":
                sub = e["agent"] != "main"
                blocks = blocks_of(e["request"]["messages"], e["request"]["tools"],
                                   first_user="brief" if sub else "ticket")
                reply = (e["response"].get("content") or "").strip()
                if sub and reply and not e["response"].get("tool_calls"):
                    t["findings"].add(reply)  # a subagent's last reply: what its tool returns
                for b in blocks:
                    if not sub and b["kind"] == "tool_result" and b["text"].strip() in t["findings"]:
                        b["kind"] = "finding"
                    ref = hashlib.sha1(b["text"].encode()).hexdigest()[:12]
                    texts[ref] = b.pop("text")
                    b["text_ref"] = ref
                    b.pop("source", None)
                t["events"].append({"type": "call", "agent": e["agent"], "n": e["n"], "blocks": blocks,
                                    "response": e["response"], "usage": e.get("usage", {}),
                                    "seconds": e.get("seconds")})
            elif e["type"] == "note":
                t["events"].append(e)
            elif e["type"] == "end":
                seconds = round(e["t"] - t["t"], 1) if e.get("t") and t.get("t") else None
                t.update(reply=e["reply"], status=e.get("status", "ok"), actions=e.get("actions", []))
                t["events"].append({**e, "seconds": seconds})
    for t in turns.values():
        del t["t"], t["findings"]
    first = next(iter(turns.values()), {"message": ""})
    return {"id": start["conversation"], "started_at": start.get("started_at", ""),
            "ticket_id": start.get("ticket_id"), "model": start.get("model", ""),
            "title": start.get("ticket_id") or first["message"][:60], "turns": list(turns.values())}


def build_page(runs_dir: Path = RUNS) -> Path:
    """Write runs/view.html with every conversation in runs_dir, newest first."""
    texts: dict[str, str] = {}
    convs = [c for p in sorted(runs_dir.glob("*.jsonl"), reverse=True) if (c := conversation(p, texts))]
    data = json.dumps({"conversations": convs, "texts": texts}, ensure_ascii=False)
    page = (HERE / "page.html").read_text()
    page = (page.replace("/*CONTEXT_CSS*/", (HERE / "context.css").read_text())
                .replace("/*CONTEXT_JS*/", (HERE / "context.js").read_text())
                .replace("/*DATA*/", data.replace("</", "<\\/")))
    out = runs_dir / "view.html"
    runs_dir.mkdir(parents=True, exist_ok=True)
    out.write_text(page)
    return out


def _listening() -> bool:
    try:
        socket.create_connection(("127.0.0.1", PORT), timeout=0.2).close()
        return True
    except OSError:
        return False


def serve(runs_dir: Path = RUNS) -> str:
    """Serve runs_dir on localhost:PORT, unless it already is, and return the page's address.

    The server runs in the background and outlives this process, so a later
    call finds it running and only returns the address.
    The codespace's "Open in Browser" pop-up for the port opens its root, not
    view.html, so an index.html at the root sends the browser on to view.html.
    """
    runs_dir.mkdir(parents=True, exist_ok=True)
    (runs_dir / "index.html").write_text('<!doctype html><meta http-equiv="refresh" content="0; url=view.html">\n')
    if not _listening():
        subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1",
                          "--directory", str(runs_dir)],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        for _ in range(50):  # wait for it to listen, so the browser doesn't open on nothing
            if _listening():
                break
            time.sleep(0.1)
    return f"http://localhost:{PORT}/view.html"
