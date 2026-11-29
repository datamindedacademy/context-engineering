---
layout: default
outline: 2
label: 'Workshop setup'
class: sm
clicks: 0
notes: frame/notes/02-workshop-setup.md
diagram:
  repo:
    cap: THE REPOSITORY
    url: [github.com/, datamindedacademy/, context-engineering]
    qr: /images/frame/repo-qr.svg
  steps:
    - { b: Open it in Codespaces, btn: [Code, New with options] }
    - { b: Paste your OpenRouter key, field: MODEL_API_KEY, btn: [Create codespace] }
    - { b: Choose Allow, btn: [Allow] }
    - { b: Check that it runs, code: ['cd exercises', 'uv run python 2-mcp/agent.py --list', 'uv run python 2-mcp/agent.py broken-headphones'] }
    - { b: Open the viewer, path: runs/view.html }
---

# Workshop setup

<FrameSetup />
