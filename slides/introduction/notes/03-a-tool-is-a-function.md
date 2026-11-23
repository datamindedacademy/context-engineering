~2 min. The model still only writes text. A tool turns some of that text into an action. Under the hood a tool is a function that the builder writes. The model does not run it: the harness does. On the left, the window again: the instructions at its floor, and the ticket. The slot between them is for the tool list.

[click] The function gets a name and a description: what it does and when to use it. The harness puts the name and description of every tool in the window, in the tool list, at every step. That is the only way the model knows the tool exists, and it picks a tool by its description. The provider's docs: the model "determines when to call a tool based on the user's request and the tool's description". https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

[click] When the model wants to act, it writes a tool call: the tool's name and the input, as text. The harness reads the call and runs the function with that input.

[click] What the function returns is the tool result. The harness puts it in the window, and the model reads it at the next step. In the docs' words: "Your code runs the operation and sends back a tool_result." Both the tool list and the result count toward the window. https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the assistant is the harness, and the tool list is the list of errands the assistant can run. The consultant writes a note, "fetch this customer's orders". The assistant runs the errand and puts the answer in the folder.

Bridge: the result is in the window for the step that needed it. What happens to it after that step?
