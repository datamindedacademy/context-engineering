"""Rebuild the viewer page from the traces in runs/, and open it. Provided.

    uv run python -m lab.view
    uv run python -m lab.view --no-open
"""

import argparse
import webbrowser

from lab.view import build_page

if __name__ == "__main__":
    p = argparse.ArgumentParser(prog="python -m lab.view")
    p.add_argument("--no-open", action="store_true", help="only write the page, don't open a browser")
    a = p.parse_args()
    page = build_page()
    print(f"Wrote {page}")
    if not a.no_open:
        webbrowser.open(page.as_uri())
