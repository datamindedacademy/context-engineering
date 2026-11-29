~3 min, plus the build. Before the first exercise, everyone opens the course repository in GitHub Codespaces. Start it now: the first build takes a few minutes, and the next slide fills the wait.

Open the repository page, github.com/datamindedacademy/context-engineering: the QR code on the slide opens it on a phone, the URL is under it. Click the "Open in GitHub Codespaces" badge, or Code, then Codespaces, then the three dots, then New with options. Use one of these two: only the options page asks for the API key. The plain "Create codespace on main" button skips it, and then you have to put the key in exercises/.env yourself. The devcontainer installs Python 3.14, uv and Node, runs uv sync, creates exercises/.env and installs opencode. If a setup step fails, the end of the creation log names the steps to run again.

The API key: the options page lists a recommended secret, MODEL_API_KEY. It is an OpenRouter key, used by the support agent and by opencode. Fill it in, then choose Create codespace, and nobody has to edit .env. https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/specifying-recommended-secrets-for-a-repository [speaker: where the key comes from]

When the codespace opens, VS Code asks whether to allow automatic tasks in this folder. Choose Allow: that opens a terminal at the bottom (this step is not on the slide; say it when the room gets the question). Ctrl+Esc (Cmd+Esc on a Mac) opens opencode, the coding assistant, next to the editor.

Then check that the agent runs. In the terminal: cd exercises, then uv run python 1-rag/agent.py sweater-return (the agent of the first exercise, on its first ticket), which sends one ticket and prints the tool calls and the reply. Every chapter's agent takes the same commands; this check uses the MCP chapter's agent, as the exercises README does.

Every run is recorded in exercises/runs/, and one page shows them all: runs/view.html (exercises/runs/view.html from the top of the repository). Open it in a browser once, then reload it after each run. Left: the conversations. Right: the context window of each model call, filling from the floor up, as on the slides. [verify: runs/view.html opens from a Codespace; see exercises/ACTION-POINTS.md, Setup]

Working on your own machine instead: install uv, run uv sync, copy exercises/.env.example to exercises/.env and put the key in it.

Bridge: the agent you just ran is built with Agno.
