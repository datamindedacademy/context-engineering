# Context Engineering

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/context-engineering)

Give an agent the right information, at the right time, in the right amount.

Your agent works in the demo, then gets worse on real work: it forgets instructions halfway, picks the wrong tool, or drowns in documents. That is almost always a context problem. At each step, the model only knows what is in its context window, so the performance and quality of an agent depend on what it receives there.

In this course you learn the core ideas of context engineering (context, memory, progressive disclosure) and the technologies that put them into practice: RAG, MCP, skills and subagents.

## What you learn

- What makes up context, such as the system prompt, instruction files and tool results.
- Why context is a finite resource, and how to avoid quality drops on long context.
- When to use the context window and when to use external storage.
- What RAG is, and its main parts: chunking, embeddings and similarity search.
- How to connect agents to tools and data with MCP: the problem it solves, its architecture and its primitives.
- What a skill is, how to write a good one, and the benefits of progressive disclosure.
- What subagents are, and how they isolate context and reduce main context bloat.

After the course you can:

- Choose the right context engineering approach for a task.
- Explain how context and memory shape agent behavior, and find failures caused by too little, too much, or the wrong context.
- Manage context for long-running agentic tasks.
- Design and build a Retrieval-Augmented Generation (RAG) pipeline.
- Build and use Model Context Protocol (MCP) servers.
- Write skills that use progressive disclosure and code execution.

## Prerequisites

- Working knowledge of Python.
- Some experience with a coding agent, such as Claude Code.

## The course

| Day | Chapter | In the exercises |
| --- | ------- | ---------------- |
| 1 | Introduction | |
| 1 | RAG | You build a search over the store's documents and give it to the agent as a tool. |
| 1 | MCP | You connect MCP servers to the agent, and you build one. |
| 2 | Skills | You move the team's procedures into a skill that the agent loads when it needs it. |
| 2 | Subagents | You hand the reading to subagents, and compare the result with one agent. |

## The exercises

In the exercises you build the customer support agent of an online store, with [Agno](https://docs.agno.com), a Python framework for agents. Every chapter gives the agent one capability, and a page shows what each change does to the context window. The same techniques apply to any agent, in any framework.

Start with [`exercises/README.md`](exercises/README.md). It explains the folder, the agent and how to run it. Then open the exercises of a chapter:

- [`exercises/1-rag/README.md`](exercises/1-rag/README.md)
- [`exercises/2-mcp/README.md`](exercises/2-mcp/README.md)
- [`exercises/3-skills/README.md`](exercises/3-skills/README.md)
- [`exercises/4-subagents/README.md`](exercises/4-subagents/README.md)

## Repository layout

| Folder | Content |
| ------ | ------- |
| [`exercises/`](exercises/) | The store's data, and one numbered folder per chapter with its agent and its exercises. This is where you work. |
| [`support/`](support/) | The code that runs the exercises. Installed by `uv sync`. You do not need to read it. |
| [`slides/`](slides/) | The slides of the course. |

## Getting started in GitHub Codespaces

A codespace is the quickest way to start: everything is installed for you.

1. Click the **Open in GitHub Codespaces** badge above. On the repository page, the same
   page is under **Code → Codespaces → ... → New with options**.
2. Fill in the `MODEL_API_KEY` secret on that page: your API key for the model. With the
   secret set, you don't have to edit `.env`.
3. Click **Create codespace**. The first build takes a few minutes. If a setup step
   fails, the creation log ends with the steps to rerun.
4. When the codespace opens, VS Code asks whether to allow automatic tasks in this
   folder: choose **Allow**. That opens a terminal at the bottom.

If you created the codespace without the secret, put the key in `exercises/.env`, after
`MODEL_API_KEY=`.

The codespace has Python 3.14, `uv`, Node, the MCP Inspector and
[opencode](#a-coding-assistant).

## Getting started locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
uv sync
```

```bash
cp exercises/.env.example exercises/.env
```

Put your API key in `exercises/.env`, after `MODEL_API_KEY=`. Any provider that speaks
the OpenAI chat format works: the file also holds the URL and the name of the model.

Run anything through `uv run`. To check your setup:

```bash
cd exercises
uv run python 1-rag/agent.py --list
```

The MCP chapter also uses the MCP Inspector and opencode. The Inspector needs a recent
[Node.js](https://nodejs.org) (the current LTS works):

```bash
npm install -g @modelcontextprotocol/inspector@2.16.0
```

For opencode, follow [its install guide](https://opencode.ai/docs/).

## A coding assistant

The codespace comes with [opencode](https://opencode.ai), a coding assistant for the
terminal. Use it to read code you didn't write, or to draft a tool or an MCP server.

In VS Code, press **Ctrl+Esc** (**Cmd+Esc** on a Mac) to open it next to the editor. Or
start it in a terminal, from the folder you work in:

```bash
cd exercises
opencode
```

`opencode.json` at the root of the repository sets its model, and it uses the same
`MODEL_API_KEY` as the exercises. It reads the key from the environment, not from
`exercises/.env`: with the Codespaces secret set that works out of the box, otherwise
run `export MODEL_API_KEY=...` first.

## Further reading

- [TechEx: MCP 101, the Model Context Protocol for AI Agents](https://hub.knowledge.dataminded.com/publications/techex/season-1/mcp-101-the-model-context-protocol-for-ai-agents/)

## License

[MIT](LICENSE).
