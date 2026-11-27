---
layout: default
outline: 2
label: 'Workshop setup'
class: sm
clicks: 0
notes: frame/notes/02-workshop-setup.md
diagram:
  steps:
    - b: Open the repository in Codespaces, with options
      s: '<code>github.com/datamindedacademy/context-engineering</code>: the Codespaces badge, or Code → … → New with options'
    - b: Fill in your OpenRouter API key
      s: 'That page asks for the secret <code>MODEL_API_KEY</code>; then choose Create codespace'
    - b: Choose Allow
      s: 'VS Code asks to allow automatic tasks in this folder; that opens a terminal'
    - b: Check that the agent runs
      s: 'It lists the tickets, then answers one'
      code: ['cd exercises', 'uv run python 2-mcp/agent.py --list', 'uv run python 2-mcp/agent.py broken-headphones']
    - b: Open the viewer
      s: '<code>exercises/runs/view.html</code> shows what the model read; reload it after each run'
---

# Workshop setup

<FrameSetup />
