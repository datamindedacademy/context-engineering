"""Rebuild the viewer page from the traces in runs/, and open it. Provided.

    uv run python -m support.view
    uv run python -m support.view --no-open

In a codespace it opens http://localhost:8765/view.html (see serve()).
"""

import argparse
import webbrowser

from support.view import IN_CODESPACE, build_page, serve

if __name__ == "__main__":
    p = argparse.ArgumentParser(prog="python -m support.view")
    p.add_argument("--no-open", action="store_true", help="only write the page, don't open a browser")
    a = p.parse_args()
    page = build_page()
    address = serve() if IN_CODESPACE else page.as_uri()
    print(f"Wrote {page}")
    if IN_CODESPACE:
        print(f"Served at {address}: reload that tab to see new runs")
    if not a.no_open:
        webbrowser.open(address)
