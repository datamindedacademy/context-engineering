~2.5 min. Put the pieces together and you get the agent loop. The harness sends the window to the model. The model writes a tool call. The harness runs the tool and adds the result to the window. Then again, until the model writes the reply. Each pass through this loop is a turn: one step of the agent, one call to the model. At the floor of the window, before the first turn: the instructions, the tool list and the user message. The example that comes next has its own name for the user message.

[click] Turn one. The model writes a tool call: that is the model's own output, and it goes into the window. The harness runs the tool, and the tool result goes in on top.

[click] Turn two: another call and another result, on top. The first ones are still there. Nothing leaves the window on its own. Only the builder can take something out.

[click] At the end, the model writes the reply. That is its output too, written on top of everything else.

[click] And here is the point of this part. The model keeps nothing between calls. It has no memory of the last turn. So at every turn the harness sends the whole window again, and the model reads all of it again: the instructions, the tool list, the user's message, its own tool calls, every tool result so far. The provider's docs: "previous turns are preserved completely", and everything in the request counts toward the window, "including tool results". https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the folder only gets thicker, and before each note the consultant reads the whole folder again, their own notes included.

So everything that goes into the window is not read once: it is read at every later turn. The instructions, the tool list, and every result a tool returns.

Bridge: here is the agent of this course, and what lands in its window.
