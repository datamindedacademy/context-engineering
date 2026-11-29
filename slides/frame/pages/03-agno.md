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
    - { term: instructions, agno: '<code>system_message=</code>', inCode: true }
    - { term: tool, agno: 'a function, or a <code>Toolkit</code>', inCode: true }
    - { term: search, agno: '<code>knowledge=</code>, or a tool' }
    - { term: skill, agno: '<code>skills=</code>' }
    - { term: MCP server, agno: '<code>MCPTools(...)</code>' }
    - { term: subagent, agno: 'an <code>Agent</code> inside a tool' }
---

# The exercises build the support agent with Agno

<FrameAgno>

```python {8,9}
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
