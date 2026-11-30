~1.5 min. You know this from the agents course. The harness is the program around the model: the code that calls the model, again and again, until the task is done. The model sits inside it.

[click] The harness gives the model two things. The first is the context window: the fixed-size input the model reads at each call. The window starts empty, and everything in it is what the harness puts there: the instructions, which tell the model its job (its role, its rules, the tone and the format of its answers; the system prompt), the user's message, and later the tool results. What is in the window at one step is the context. The provider's docs: the context window is "all the text a language model can reference when generating a response", "different from the large corpus of data the language model was trained on". https://platform.claude.com/docs/en/build-with-claude/context-windows

[click] The second is the tools: functions that the harness can run when the model asks for them. They answer the three limits: a tool can look up what the model was not trained on, it can act, and it can compute exactly. The next slide opens one.

[click] A model in a harness is an agent: a model that reads its window, asks for a tool, reads the result, and goes on until the task is done.

The consultant again: the harness is the assistant at the consultant's desk. The assistant puts a folder on the desk, the context window, and runs the errands that the consultant writes down.

Bridge: what is a tool, under the hood?
