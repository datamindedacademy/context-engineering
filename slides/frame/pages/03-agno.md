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
    - { term: instructions, agno: '<code>system_message=</code>' }
    - { term: tool, agno: 'a function, or a <code>Toolkit</code>' }
    - { term: search, agno: '<code>knowledge=</code>, or a tool' }
    - { term: skill, agno: '<code>skills=</code>' }
    - { term: MCP server, agno: '<code>MCPTools(...)</code>' }
    - { term: subagent, agno: 'an <code>Agent</code> inside a tool' }
---

# The exercises build the support agent with Agno

<FrameAgno>

```python
class StoreTools(Toolkit):
    def read_orders(self, customer_id: str):
        """Read the orders of a customer."""
        return store.orders_of(customer_id)


agent = Agent(
    model=OpenAILike(id=os.getenv("MODEL")),
    system_message=instructions,
    tools=[StoreTools()],
)
```

</FrameAgno>
