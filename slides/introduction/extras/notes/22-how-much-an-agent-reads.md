~1.5 min. Count the tokens of one agent task: what the model writes and what it reads. Each square is the same number of tokens.

[click] What it writes: one square. In an agent, the output is mostly short: a tool call, and at the end the reply.

[click] What it reads: about a hundred squares. A team that runs an agent product in production reports: "the average input-to-output token ratio is around 100:1", and "the context grows with every step". A typical task of theirs takes "around 50 tool calls on average". Most of what it reads is the same window, sent again at every step: the instructions, the tool list, the ticket and every result so far. https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus

So every token you put in the window is read many times: once per step that follows. Providers can keep the unchanged start of the window ready from the last step, a cache, and charge less for it: for one provider 0.30 against 3 dollars per million tokens. That makes rereading cheaper, not shorter: the model still reads it all.

The consultant again: one short letter out, after reading the whole folder again.

Bridge: stands on its own. In the flow it fits after "The model rereads the whole window every step", as the size of the rereading.
