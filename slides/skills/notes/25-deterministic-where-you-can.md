~1.5 min. One step of the broken-item procedure: count the days since delivery. The headphones, order 4417, were ordered on 12 February; they were backordered and delivered on 3 March, almost 3 weeks later. Today, in the example, is 18 March. The store's policy counts the 30 days from the delivery date, not from the order date.

[click] When the step is written in words in SKILL.md, the model does the count itself, and the count can differ from run to run. Here the third run counts from the order date: 34 days, about 5 weeks, past the 30 days, and the customer gets no refund. The words were the same each time; the answer was not. [verify] with the course model before the session that a run can count from the order date. Until then, say that this run is an illustration of the mistake, not a measured result.

[click] As a script, refund_facts.py takes the order number and prints the days since delivery: 15 days, about 2 weeks, every run. Same input, same output. The wrong run in words stays coral: that is the one difference to see. The provider's engineering article: "because code is deterministic, this workflow is consistent and repeatable" (https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills). Its guide on writing skills: "Prefer scripts for deterministic operations", and give the model a specific script with few or no parameters when "Operations are fragile and error-prone" or "Consistency is critical" (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

Words stay for what needs judgement: does the description show damage, how to say sorry. A step with one right answer, a count of days or a sum of amounts, goes in a script. This is "do in code what needs no model" from the introduction, inside a skill.

The runbook: it says "use the calculator", not "work it out in your head".

Where it fits: beside "A script runs outside the window". That slide shows where the script runs; this one shows why the step goes in code.
