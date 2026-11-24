"""Count tokens. Provided.

Every model has its own tokenizer, so a count from one tokenizer is an
estimate for the others. We use OpenAI's o200k encoding for every block:
close enough to compare blocks with each other. The total that the model's
API reports for each call is in the trace too, as `usage`.
"""

from functools import lru_cache


@lru_cache(maxsize=1)
def _encoding():
    try:
        import tiktoken

        return tiktoken.get_encoding("o200k_base")
    except Exception:  # no network on first use, or tiktoken missing
        return None


def count(text: str) -> int:
    if not text:
        return 0
    enc = _encoding()
    if enc is None:
        return max(1, len(text) // 4)
    return len(enc.encode(text, disallowed_special=()))
