~1.5 min. Every tool the agent can call sits in the window as a description, in the tool list, at every turn. What happens when the list gets long? A research team tested it: the model has to pick the one right tool for a task from a long list of tool descriptions.

[click] With every tool description in the window, the model picked the right tool 14 times out of 100: 13.62% in the paper. https://arxiv.org/abs/2505.03275

[click] With only the few tools that a search finds for the task, 43 out of 100: 43.13%, about three times as often. Same model, same tasks. What changed is the tool list: every tool, against the few a search picked for the task. So part of the gain is the shorter list and part is the search choosing well. The paper is a preprint, with one model. This is load it just in time, for the tool list.

Others report the same direction. A model provider: "The most common failures are wrong tool selection and incorrect parameters, especially when tools have similar names", and on its own tests, loading tools by search raised one model from 49% to 74%. https://www.anthropic.com/engineering/advanced-tool-use A small, quantized open model failed a task with 46 tools and succeeded with 19 (Less is More, 2025). https://arxiv.org/abs/2411.15399

Look-alikes again: tools with similar names are the tool list's version of the look-alike orders.

The consultant again: a desk drawer with fifty stamps that look almost the same. The more stamps, the more often the wrong one lands on the letter.

Bridge: stands on its own. In the flow it fits after a tool does what the model can't, as the cost of a long tool list.
