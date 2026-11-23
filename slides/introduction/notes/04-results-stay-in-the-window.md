~2 min. Put the pieces together and you get the agent loop. The harness sends the window to the model. The model writes a tool call. The harness runs the tool and adds the result to the window. Then again, until the model writes the reply. Each pass through this loop is a turn: one step of the agent, one call to the model. At the floor of the window, before the first turn: the instructions, the tool list and the ticket.

[click] Turn one: a tool call and its result land in the window.

[click] Turn two: another call and another result, on top. The first result is still there.

[click] Turn three: the same. Nothing leaves the window on its own. Only the builder can take something out.

[click] And at every turn, the model reads all of it again: the instructions, the tool list, the ticket and every result so far. The model keeps nothing between calls; the harness sends the whole window each time. The provider's docs: "previous turns are preserved completely", and everything in the request counts toward the window, "including tool results". https://platform.claude.com/docs/en/build-with-claude/context-windows

The consultant again: the folder only gets thicker, and before each note the consultant reads the whole folder again.

So what a tool returns matters. It is not read once: it is read at every later turn.

Bridge: here is what lands in the window for the support agent's first ticket.
