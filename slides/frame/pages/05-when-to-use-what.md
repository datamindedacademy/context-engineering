---
layout: default
outline: 5
label: 'Conclusions'
class: sm
clicks: 4
notes: frame/notes/05-when-to-use-what.md
diagram:
  cols: [Technology, Use it when, Not when, What it costs]
  rows:
    - name: RAG
      use: ['many documents that change,', 'found by what they mean']
      not: ['a short, stable page: <b>the prompt</b>', 'exact names: <b>a plain search</b>']
      cost: ['an index to keep up to date', 'answers as good as the search']
    - name: MCP
      use: ['a tool other agents also use,', 'per-user logins, or no shell']
      not: ['one agent with a shell: <b>a CLI</b>', 'or <b>a plain function</b>']
      cost: ['all its tools enter the window', 'a server to run and to trust']
    - name: Skills
      use: ['steps only some tickets need,', "in the team's own words"]
      not: ['always needed: <b>the instructions</b>', 'must always hold: <b>a check in code</b>']
      cost: ['one line per skill, every turn', 'it may not load when it should']
    - name: Subagents
      use: ['big or parallel side work,', 'when only the result matters']
      not: ['fixed steps: <b>a workflow in code</b>', 'tightly linked steps: <b>one agent</b>']
      cost: ['more tokens in total', 'only a summary comes back']
---

# When to use what

<FrameWhenToUse />

<p v-click="4" class="sm-say" style="margin-top: 10px">Test each choice on your own tickets: run them before and after, and compare.</p>
