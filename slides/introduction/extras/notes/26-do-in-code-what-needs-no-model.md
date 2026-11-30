Extra: the full slide; the flow shows this practice as one card of "For every method: two things to keep in mind" (since 30 November 2026).

~2 min. The first practice, for all four methods. In each method, something finds, saves, drops or hands back. Some of that work needs the model's judgement. Much of it does not. Remember the third limit of the model: it predicts, so an exact answer can be wrong. Some steps have one right answer: sort the rows by date, filter them by a field, count them, compare an amount with a limit. Such a step is deterministic: the same input gives the same output every time. The model can do it, but it is the wrong component for it. On the left and on the right, the same window: the instructions, the tool list and the user message. Now the same step, done twice.

[click] The model does it: the rows enter the window, the model reads every row and writes the sorted rows back, token by token. All of that is in the window, and every later step reads it again. A model provider: "sorting a list via token generation is far more expensive than simply running a sorting algorithm." https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

[click] Code does it: the rows go into code, outside the window. That code is a tool, as in Part 1: the model calls it, the harness runs it, and only its result enters the window. The provider's docs say it this way: "Only the script's output consumes tokens." https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices So the output still costs tokens: keep it small.

[click] And code gives the same result every time. The model can give a different result on each run. Same source: "many applications require the deterministic reliability that only code can provide." The same care point as with tools: the step in code is exact; the model's choice to call it, and with which input, is still a prediction.

The consultant again: the consultant doesn't copy the list in a new order by hand. The assistant presses sort and hands back one sorted page.

It holds for every method. In Select, the tool finds the one record in code. In Write, code saves the file. In Compress, clearing old tool results is code in the harness. The model only does the steps that need it.

Bridge: stands on its own. In the flow it fits after "For every method: two things to keep in mind", as the long form of one of its two cards.
