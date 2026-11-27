~1.5 min. The window as we left it, grey: the broken-item skill is loaded for the headphones ticket.

[click] Step 2 of the skill says: run the script refund_facts.py with the order number, and "use its numbers: do not count days or add amounts yourself". The agent calls the script, and the harness runs it outside the window. The script's code never enters the window. The provider's docs: Claude "runs them through bash and receives only the output (the script code itself never enters context)" (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

[click] Only the output comes back. On the slide, two of its real lines: the delivery date, 3 March, and 15 days since delivery. It also prints the order (4417), the item, the order date, the item price and the refund amount, 89 euro. In the exercise this output is about 90 tokens. The agent no longer counts days itself, so it can't count from the order date by mistake: the headphones were backordered, ordered on 12 February and delivered weeks later.

This is "do in code what needs no model" from the introduction, inside a skill: counting days and adding amounts have one right answer, so a script does them. The procedure and the policy still decide what the numbers mean.

That is all there is to a skill: a folder, a file with two fields, and three levels. Building one is the easy part.

Bridge: the hard part is writing one that loads on the right tickets and holds only what the model needs. That is Part 2.
