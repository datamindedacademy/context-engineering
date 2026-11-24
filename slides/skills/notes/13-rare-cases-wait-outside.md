~2 min. One more rule for the body. Every ticket that loads the skill reads the whole body. So what about a case that only a few tickets have? A what if: the team adds the case of an item sold by a partner. The store's policy on partner items says the partner handles the refund, and our refund limit and return window do not apply (policies/marketplace.md in the exercise data). In the body, every broken-item ticket reads it.

[click] Move it to a file in references, and leave one line in the body that says when to read it. This is the partner-items.md we saw in the folder at the start of Part 1. The body gets shorter. The creators' guide: SKILL.md "serves as an overview that points Claude to detailed materials as needed" (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

[click] Three broken-item tickets from the exercise data: Lena's headphones, Ines's earbuds, and the vacuum cleaner with a cracked dust container, also from Ines. Each loads the skill and reads the body. None is an item sold by a partner, so none opens the reference. It stays on disk and costs nothing: reference files "don't consume context tokens until actually read".

[click] Only the rare ticket, an item sold by a partner, follows the line to the reference and reads it. This is the third level, from when we saw a skill enter the window, and it is load it just in time once more, inside the skill.

On the slide the partner case is short, to fit. In a real skill a reference holds a page or more: the partner's conditions, how to pass the ticket on, what to tell the customer. The broken-item skill of the exercise has no references: its body is short. The two in the folder slide, partner-items.md and warranty.md, are made up for the slides. A reference earns its place when a case is rare and its text is long; the guide's own line is to split the body when it nears 500 lines. If you split, "keep references one level deep": link every reference file straight from SKILL.md, because the model may only preview a file it reaches through another reference.

The runbook: the appendix at the back. You turn to it only for the case that needs it.

Bridge: so far all the know-how went into a skill. Is a skill always the right place for it?
