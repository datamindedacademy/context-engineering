"""Record what the model reads at every call. Provided.

Agno talks to the model over HTTP. We give the agent's model an HTTP client
that writes down every request and every response: the exact messages and
tool definitions the model received, whatever Agno or an MCP server put in.

One conversation is one file, `runs/<conversation>.jsonl`, one JSON object
per line:

| type  | what it is                                                          |
| ----- | ------------------------------------------------------------------- |
| start | the conversation: its ticket, customer and model                    |
| turn  | a message to the agent (one Agno run)                               |
| call  | one model call: the request (messages, tools) and the response      |
| end   | the agent's reply to that message, and the actions it took          |
| note  | anything else worth seeing: an error, a refused request             |

A subagent's model calls go in the same file, under its own name (its lane):
call record(subagent) after you build it. See record() below.

The viewer turns these files into a page: uv run python -m support.view
"""

import json
import time
from datetime import datetime
from pathlib import Path

import httpx

RUNS = Path(__file__).resolve().parent.parent / "exercises" / "runs"

_current: "Trace | None" = None  # the conversation being recorded in this process


def record(agent, lane: str | None = None):
    """Record a subagent's model calls in the current conversation, in a lane of its own.

    Call it on the subagent before you run it. The lane is the agent's name unless you
    give one; a second subagent with the same name in the same message gets "name 2".
    Without a conversation (an agent run outside its chapter's `agent.py`) it does nothing.
    Returns the agent.
    """
    if _current is not None:
        _current.subagent(agent, lane or agent.name or "subagent")
    return agent


class Trace:
    """One conversation with the agent. Attach it to an agent to record its model calls."""

    def __init__(self, name: str = "", meta: dict | None = None, runs_dir: Path = RUNS):
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        self.id = "-".join(p for p in [stamp, name] if p)
        runs_dir.mkdir(parents=True, exist_ok=True)
        self.path = runs_dir / f"{self.id}.jsonl"
        self.turn_n = 0
        self._calls: dict[str, int] = {}  # model calls per agent, in this turn
        self._lanes: set[str] = set()  # the subagents' lanes in this turn
        global _current
        _current = self
        self._write({"type": "start", "conversation": self.id,
                     "started_at": datetime.now().isoformat(timespec="seconds"), **(meta or {})})

    def _write(self, event: dict):
        event.setdefault("t", round(time.time(), 3))
        with self.path.open("a") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    # --- the conversation -------------------------------------------------------

    def turn(self, message: str):
        """A new message to the agent."""
        self.turn_n += 1
        self._calls = {}
        self._lanes = set()
        self._write({"type": "turn", "turn": self.turn_n, "message": message})

    def end(self, reply: str, status: str = "ok", actions: list[dict] | None = None):
        self._write({"type": "end", "turn": self.turn_n, "reply": reply, "status": status,
                     "actions": actions or []})

    def note(self, text: str, agent: str = "main", **data):
        self._write({"type": "note", "turn": self.turn_n, "agent": agent, "text": text, **data})

    # --- recording the model calls ------------------------------------------------

    def attach(self, agent, lane: str = "main"):
        """Record every model call of this Agno agent, under its own name (lane) in the viewer.

        Agno hooks mark where each message starts and ends.
        """
        agent.model.http_client = self.http_client(lane)
        agent.pre_hooks = [*(agent.pre_hooks or []), self._on_start]
        agent.post_hooks = [*(agent.post_hooks or []), self._on_end]
        return agent

    def subagent(self, agent, lane: str):
        """Record a subagent's model calls under its own lane, in the current turn.

        Unlike attach(), it adds no hooks: a subagent's run is part of the main agent's turn.
        """
        name, k = lane, 1
        while name in self._lanes or name == "main":
            k += 1
            name = f"{lane} {k}"
        self._lanes.add(name)
        agent.model.http_client = self.http_client(name)
        return agent

    def _on_start(self, run_input):
        self.turn(run_input.input_content_string())

    def _on_end(self, run_output):
        from support.store import store
        from support.view import build_page

        self.end(str(run_output.content or ""), actions=store.actions)
        build_page()  # so a reload of runs/view.html shows this message already

    def http_client(self, lane: str = "main") -> httpx.AsyncClient:
        """An HTTP client that writes each chat request and its response to the trace."""
        started: dict[int, float] = {}

        async def on_request(request: httpx.Request):
            started[id(request)] = time.monotonic()

        async def on_response(response: httpx.Response):
            request = response.request
            if not request.url.path.endswith("/chat/completions"):
                return
            try:
                await response.aread()
                self._record(lane, request, response, time.monotonic() - started.pop(id(request), time.monotonic()))
            except Exception as e:  # never break the run because of the trace
                self.note(f"Could not record a model call: {e}", agent=lane)

        return httpx.AsyncClient(timeout=httpx.Timeout(600, connect=10),
                                 event_hooks={"request": [on_request], "response": [on_response]})

    def _record(self, lane: str, request: httpx.Request, response: httpx.Response, seconds: float):
        body = json.loads(request.content or b"{}")
        if response.status_code >= 400:
            self.note(f"The model API answered {response.status_code}: {response.text[:500]}", agent=lane)
            return
        if body.get("stream"):
            self.note("A streamed model call: its response is not recorded.", agent=lane)
            out = {}
        else:
            out = response.json()
        n = self._calls[lane] = self._calls.get(lane, 0) + 1
        choice = (out.get("choices") or [{}])[0]
        self._write({
            "type": "call",
            "turn": self.turn_n,
            "agent": lane,
            "n": n,
            "model": body.get("model", ""),
            "request": {"messages": body.get("messages", []), "tools": body.get("tools", [])},
            "response": choice.get("message", {}),
            "usage": out.get("usage") or {},
            "seconds": round(seconds, 2),
        })
