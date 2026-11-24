~2 min. The model still only writes text. A tool turns some of that text into work. Under the hood a tool is a function that the builder writes. The model does not run it: the harness does. On the left, the window again: the instructions at its floor, and the user message. The user message is what the user asks the agent to do. The slot between them is for the tool list.

[click] A tool answers the three limits. It can act: send a refund, write a file. It can look up what the model was not trained on: the customer's orders, today's data. And it can compute: code sorts, counts and compares the same way every time. One care point: the step that runs in code is exact. Whether the model calls the tool, and with which input, is still a prediction. A tool makes one step exact; it does not make the agent exact.

[click] The function gets a name and a description: what it does and when to use it. The harness puts the name and description of every tool in the window, in the tool list, at every step. That is the only way the model knows the tool exists, and it picks a tool by its description. The provider's docs: the model "determines when to call a tool based on the user's request and the tool's description". https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

[click] When the model wants to use the tool, it writes a tool call: the tool's name and the input, as text. The harness reads the call and runs the function with that input.

[click] What the function returns is the tool result. The harness puts it in the window, and the model reads it at the next step. In the docs' words: "Your code runs the operation and sends back a tool_result." Both the tool list and the result count toward the window. https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the assistant is the harness, and the tool list is the list of errands the assistant can run. The consultant writes a note, "fetch this customer's orders". The assistant runs the errand and puts the answer in the folder.

Bridge: the result is in the window for the step that needed it. What happens to it, and to everything else in the window, at the next turn?
