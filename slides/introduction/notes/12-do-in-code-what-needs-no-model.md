~2 min. Some steps have one right answer: sort the rows by date, filter them by a field, count them, compare an amount with a limit. Such a step is deterministic: the same input gives the same output every time. The model can do it, but it is the wrong component for it. On the left and on the right, the same window: the instructions, the tool list and the ticket. Now the same step, done twice.

[click] The model does it: the rows enter the window, the model reads every row and writes the sorted rows back, token by token. All of that is in the window, and every later turn reads it again. A model provider: "sorting a list via token generation is far more expensive than simply running a sorting algorithm." https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

[click] Code does it: the rows go into code, outside the window. That code is a tool, as in Part 1: the model calls it, the harness runs it, and only its result enters the window. The provider's docs say it this way: "Only the script's output consumes tokens." https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices So the output still costs tokens: keep it small.

[click] And code gives the same result every time. The model can give a different result on each run. Same source: "many applications require the deterministic reliability that only code can provide."

The consultant again: the consultant doesn't copy the list in a new order by hand. The assistant presses sort and hands back one sorted page.

Bridge: the orders tool has a step like this: finding the one order that the ticket is about.
