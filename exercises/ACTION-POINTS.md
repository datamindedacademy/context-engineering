# Exercise action points

Source: the review of the slides against the exercises (2026-11-27).
For another session. Mark a point `[x]` when it is done.
Changes to the slides are in `slides/ACTION-POINTS.md`.

## Setup

- [ ] Add a setup check to the repository, so the workshop setup does not use an exercise as its test: one command (for example `uv run python -m support.check`) that checks the key, makes one model call with one tool call, writes a run for the viewer, and prints what is wrong when a step fails. Then put that command on the "Workshop setup" slide (it shows `uv run python 1-rag/agent.py sweater-return` until then) and in the READMEs.
- [ ] Verify that `runs/view.html` opens in Codespaces. `support/view/__main__.py` opens a `file://` path inside the container. If it does not open, serve the `runs` folder on a forwarded port or add the Live Preview extension, and document the step.
- [ ] Document where the API key comes from: the trainers supply it, or each participant makes an OpenRouter account.
- [ ] Root `README.md`: replace "We use Claude Code in the exercises". The exercises use Agno and opencode.
- [ ] Root `README.md`, Codespaces: the path "Code → Codespaces → Create codespace on main" does not ask for the `MODEL_API_KEY` secret. Name the badge link or "New with options".
- [ ] Root `README.md`, local setup: add the `.env` copy step, the Node and Inspector step, and the opencode install.
- [ ] Notebook outside VS Code: add `jupyterlab` to the project, or say "use VS Code".
- [ ] `exercises/README.md`: mark the `cp exercises/.env.example exercises/.env` step as "local only".
- [ ] Pin the Node version in the devcontainer (Inspector 2.16.0 needs Node 22 or later).
- [ ] Optional: build the indexes and download the embedding model in `.devcontainer/setup.sh`, so the first search is not slow.

## Data

- [ ] `data/tickets.json`, ticket `broken-headphones`: the text gives the order number ("My headphones from order 4417 arrived broken. I'd like my money back."). The Introduction slides quote "I want a refund for the broken headphones I bought last month", with no order number, and the story depends on that. Make the two the same (decide with Mario).
- [ ] `data/orders.json`, order 1794 (December 2022): the Introduction slide shows it as refunded. In the data it is delivered with a succeeded charge. Mark it as returned and refunded, or change the story.

## 1-rag

- [ ] Notebook: use the ticket text of the README and the slides ("The merino sweater I bought last month...").
- [ ] EX 5: say that the past case comes with Advanced A. The slides show a past case in the repaired reply.
- [ ] Notebook step 1: `METHOD` starts as "recursive", but the TODO says to try "recursive" and "by heading". Make them agree.
- [ ] Optional: add a cell that compares embedding models, or leave it out (the slide notes will not promise it).

## 2-mcp

- [ ] Do not commit the filled-in `shipment_status` tool in `2-mcp/servers/shipping.py`. It is the solution of EX 3.
- [ ] Use one Inspector command in the exercise and the slides (`mcp-inspector` or `npx @modelcontextprotocol/inspector`).

## 3-skills

- [ ] `procedures/late-parcel.md` step 2 says "Search the policies". The agent has no search tool. Reword or accept.

## To decide with the slides

- [ ] The name of the skill: the exercise says `refund`, the slides say `broken-item`. If the exercise side changes, rename `skills/refund/` and its mentions.
