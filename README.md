# Context Engineering

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/context-engineering)

Give an agent the right information, at the right time, in the right amount.

Your agent works in the demo, then gets worse on real work: it forgets instructions halfway, picks the wrong tool, or drowns in documents. That is almost always a context problem. At each step, the model only knows what is in its context window, so the performance and quality of an agent depend on what it receives there.

In this course you learn the core ideas of context engineering (context, memory, progressive disclosure) and the technologies that put them into practice: skills, subagents, MCP and RAG. You build a skill, a Model Context Protocol (MCP) server and a Retrieval-Augmented Generation (RAG) pipeline in hands-on exercises.

We use Claude Code in the exercises because it is easy to set up and use. The same techniques apply when you build your own agents.

## What you learn

- What makes up context, such as the system prompt, instruction files and tool results.
- Why context is a finite resource, and how to avoid quality drops on long context.
- When to use the context window and when to use external storage.
- What a skill is, how to write a good one, and the benefits of progressive disclosure.
- What subagents are, and how they isolate context and reduce main context bloat.
- How to connect agents to tools and data with MCP: the problem it solves, its architecture and its primitives.
- What RAG is, and its main parts: chunking, embeddings and similarity search.

After the course you can:

- Choose the right context engineering approach for a task.
- Explain how context and memory shape agent behavior, and find failures caused by too little, too much, or the wrong context.
- Manage context for long-running agentic tasks.
- Write skills that use progressive disclosure and code execution.
- Build and use MCP servers.
- Design and build a RAG pipeline.

## Prerequisites

- Working knowledge of Python.
- Some experience with a coding agent, such as Claude Code.

## Course outline

| Day | Chapter | Duration |
| --- | ------- | -------- |
| 1 | Introduction | 0.5h |
| 1 | RAG | 1.5h to 2h |
| 1 | MCP | 2h |
| 2 | Recap of day 1 | |
| 2 | Skills | 1.5h to 2h |
| 2 | Subagents | 1h |

## Repository layout

| Folder | Content |
| ------ | ------- |
| [`slides/`](slides/) | The Slidev deck. One file per chapter. See [`slides/README.md`](slides/README.md). |
| [`exercises/`](exercises/) | The agent you build, the store's data, and one numbered folder per chapter with its exercises. |
| [`solutions/`](solutions/) | Reference solutions, one folder per chapter. |
| [`support/`](support/) | The code that runs the exercises. Installed by `uv sync`. |

## Getting started in GitHub Codespaces

Click the badge above, or **Code → Codespaces → Create codespace on main** on the
repository page. The devcontainer builds Python 3.14, `uv` and Node, runs `uv sync`,
creates `exercises/.env` and installs opencode. The first build takes a few minutes; if a
setup step fails, the creation log ends with the steps to rerun. Codespaces asks for a
`MODEL_API_KEY` secret when you create the codespace: fill it in, and you don't have to
edit `.env`.

When the codespace opens, VS Code asks whether to allow automatic tasks in this folder:
choose **Allow**. That opens a terminal at the bottom. Press **Ctrl+Esc** to open
[opencode](#a-coding-assistant) next to the editor.

## Getting started locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Then:

```bash
uv sync
```

Run anything through `uv run`.

## A coding assistant

The devcontainer installs [opencode](https://opencode.ai), a coding assistant for the
terminal. `opencode.json` at the root of the repository points it at OpenRouter with
`anthropic/claude-haiku-5.5`, and it uses the same `MODEL_API_KEY` as the exercises. It reads the key
from the environment, not from `exercises/.env`: with the Codespaces secret set that works
out of the box, otherwise `export MODEL_API_KEY=...` first. In VS Code, press **Ctrl+Esc**
(**Cmd+Esc** on a Mac) to open it next to the editor, or run **Tasks: Run Task → opencode**
and pick the folder to start it in. Or start it in a terminal, from the folder you work in:

```bash
cd exercises
opencode
```

Use it to read code you didn't write, or to draft a tool or an MCP server.

## Further reading

- [TechEx: MCP 101, the Model Context Protocol for AI Agents](https://hub.knowledge.dataminded.com/publications/techex/season-1/mcp-101-the-model-context-protocol-for-ai-agents/)

## License

[MIT](LICENSE).
