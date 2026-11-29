~2 min. Put the pieces together and you get the agent loop. The harness sends the window to the model. The model writes a tool call. The harness runs the tool and adds the result to the window. Then again, until the model writes the reply. Each pass through this loop is a turn: one step of the agent, one call to the model. Here are three turns of one task, one window per turn. Turn one starts with the instructions, the tool list and the user message.

[click] At turn one, the model reads that and writes a tool call. The call is the model's own output, and it goes into the window. The harness runs the tool, and the tool result goes in on top.

[click] Turn two. The window now holds the first tool call and its result, and the model reads all of it to write the next tool call. Nothing left the window. Only the builder can take something out.

[click] Turn three: two calls and two results. The model reads all of it and writes the reply.

[click] And here is the point of this part. The model keeps nothing between calls. It has no memory of the last turn. So at every turn the harness sends the whole window again, and the model reads all of it again: the instructions, the tool list, the user's message, its own tool calls, every tool result so far. The provider's docs: "previous turns are preserved completely", and everything in the request counts toward the window, "including tool results". https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the folder only gets thicker, and before each note the consultant reads the whole folder again, their own notes included.

So everything that goes into the window is not read once: it is read at every later turn. The instructions, the tool list, and every result a tool returns.

Bridge: the window holds everything, and it all fits. So why not give the model everything? That is the next part.
