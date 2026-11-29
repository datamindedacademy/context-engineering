~2 min. One more rule for the body. Every ticket that loads the skill reads the whole body. The refund skill has one step that only a few tickets need: step 4, an item of 150 euro or more must come back first. The customer sends a photo, gets a free return label, and the refund waits until the parcel has arrived. In the body, every refund ticket reads it.

[click] Move it to a file in references, and leave one line in its place that says when to read it: "An item of 150 euro or more: read the reference item-of-150-euro-or-more.md, do what it says, and stop." This is the reference we saw in the folder at the start of Part 1, and it is what you do in the exercise. The reference opens: "The item must come back before the store refunds it. 1. Ask for a photo of the damage." The body gets shorter. (The SKILL.md on the slide is the solution's, as on the script slide: step 2 runs refund_facts.py.) The creators' guide: SKILL.md "serves as an overview that points Claude to detailed materials as needed" (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

[click] The headphones (89 euro) and the earbuds (59 euro) load the skill and read the body. Neither costs 150 euro, so neither opens the reference. It stays on disk and costs nothing: reference files "don't consume context tokens until actually read". In some runs the agent opens it to be sure; the reply stays the same.

[click] The vacuum cleaner cost 189 euro. Its ticket follows the line to the reference and reads it: in the exercise, a call to get_skill_reference. Its reply asks for a photo and says that the vacuum cleaner must come back; the refund comes after that, not now. This is the third level, from when we saw a skill enter the window, and it is load it just in time once more, inside the skill.

On the slide the reference is short, to fit. A reference earns its place when a case is rare and its text is long; the guide's own line is to split the body when it nears 500 lines. In the exercise's solution the reference adds what the reply says, and a second reference adds a voucher for a customer who had a broken item before. If you split, "keep references one level deep": link every reference file straight from SKILL.md, because the model may only preview a file it reaches through another reference.

The runbook: the appendix at the back. You turn to it only for the case that needs it.

Bridge: so far all the know-how went into a skill. Is a skill always the right place for it?
