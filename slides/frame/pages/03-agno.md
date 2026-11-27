---
layout: default
outline: 3
label: 'Workshop setup'
class: sm
clicks: 0
notes: frame/notes/03-agno.md
diagram:
  cols: [In this course, In Agno]
  logo: /images/frame/agno-logo.svg
  rows:
    - { term: instructions, agno: '<code>system_message=</code>', s: 'Agno adds nothing to it' }
    - { term: tool, agno: 'a function, or a <code>Toolkit</code>', s: 'its docstring is the description' }
    - { term: search, agno: '<code>knowledge=</code>, or your own search function as a tool', s: 'a <code>Knowledge</code> over the index' }
    - { term: skill, agno: '<code>skills=</code>', s: 'a <code>Skills</code> over the skill folders' }
    - { term: MCP server, agno: '<code>MCPTools(...)</code>', s: 'in <code>tools=</code>; it starts the server' }
    - { term: subagent, agno: 'an <code>Agent</code> inside a tool', s: 'the tool returns its reply' }
---

# The exercises build the support agent with Agno

<FrameAgno>

```python
agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    system_message=instructions,
    tools=[StoreTools()],
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)
```

</FrameAgno>
