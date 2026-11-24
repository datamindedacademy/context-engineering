"""How large is the model's context window? Provided.

The viewer draws the window at its real size, so it needs the number of
tokens the model can read at once. In order:

1. MODEL_CONTEXT_WINDOW in exercises/.env, if you set it.
2. The provider's model list (`GET <base url>/models`). OpenRouter gives a
   `context_length` for every model. The answer is kept in runs/models.json.
3. Unknown: the viewer then says so, and draws a window of 200,000 tokens.
"""

import json
import os

import httpx

from lab.trace import RUNS

CACHE = RUNS / "models.json"


def context_window(model: str, base_url: str | None) -> int | None:
    if os.environ.get("MODEL_CONTEXT_WINDOW"):
        return int(os.environ["MODEL_CONTEXT_WINDOW"])
    key = f"{base_url}|{model}"
    try:
        cache = json.loads(CACHE.read_text())
    except (OSError, ValueError):
        cache = {}
    if key not in cache and base_url:
        try:
            rows = httpx.get(f"{str(base_url).rstrip('/')}/models", timeout=4).json().get("data", [])
            sizes = {r.get("id"): r.get("context_length") or (r.get("top_provider") or {}).get("context_length")
                     for r in rows}
            cache[key] = sizes.get(model)
            RUNS.mkdir(parents=True, exist_ok=True)
            CACHE.write_text(json.dumps(cache, indent=2))
        except Exception:  # no network, or a provider without a model list
            return None
    return cache.get(key)
