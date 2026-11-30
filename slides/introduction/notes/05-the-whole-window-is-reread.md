~2 min. Put the pieces together and you get the agent loop. The harness sends the window to the model. The model writes a tool call. The harness runs the tool and adds the result to the window. Then again, until the model writes the reply. Each pass through this loop is a step: one call to the model. A turn is the whole way from the user message to the agent's reply, so one turn can hold many steps. Here are three steps of one turn, one window per step. Step one starts with the instructions, the tool list and the user message.

[click] At step one, the model reads that and writes a tool call. The call is the model's own output, and it goes into the window. The harness runs the tool, and the tool result goes in on top.

[click] Step two. The window now holds the first tool call and its result, and the model reads all of it to write the next tool call. Nothing left the window. Only the builder can take something out.

[click] Step three: two calls and two results. The model reads all of it and writes the reply. That ends the turn.

[click] And here is the point of this part. The model keeps nothing between calls. It has no memory of the last step. So at every step the harness sends the whole window again, and the model reads all of it again: the instructions, the tool list, the user's message, its own tool calls, every tool result so far. The provider's docs: "previous turns are preserved completely", and everything in the request counts toward the window, "including tool results". https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the folder only gets thicker, and before each note the consultant reads the whole folder again, their own notes included.

So everything that goes into the window is not read once: it is read at every later step. The instructions, the tool list, and every result a tool returns.

Bridge: the window holds everything the agent does, and the model reads all of it at every step. That makes the window the most important thing to look after.
