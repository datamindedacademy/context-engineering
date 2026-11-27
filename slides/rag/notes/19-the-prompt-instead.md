~1.5 min. Part 3 asks a simple question: does this set of documents need an index at all? Start with the cheapest way in. The window holds what it always holds: the instructions, the tool list and the ticket.

[click] Some documents belong in the instructions: the text at the start of every context, the slab at the floor of the window. Take the page that says when to hand a ticket to a team lead: a refund above 100 euro, a customer who mentions a lawyer, a third broken item in six months. It is one short page, it rarely changes, and every ticket checks it. Pasted into the instructions, it is there on every turn: no index to build, and no search that can miss it. (Exercise data: `exercises/data/policies/escalation.md`.) The exercise's own instructions do this with one rule: the rule for broken items sits in `instructions.md`, and the same rule is in the policies; one of the debrief questions asks what happens when the policy changes. [speaker: confirm which of the store's documents is small and stable enough; the hand-over page is our proposal.]

How small is small? A model provider's retrieval guide sets the bar at what fits: under 200,000 tokens, about 500 pages. https://www.anthropic.com/news/contextual-retrieval By that bar the store's 31,000 tokens would fit. Fitting is not enough: you saw at the start of the chapter that pasted pages are reread on every turn, bury the one passage the ticket needs, and go stale when a policy changes. So small means: small enough that rereading it costs little and buries nothing. Stable means: the pasted copy does not go stale.

[click] The rest stays behind the search: the policies and the past cases. They are large, the support team updates the policies often, the past cases grow with every ticket, and a ticket needs one passage of them. That is the paste-it-all-in problem from the start of the chapter, and the search is load it just in time.

The consultant again: the one sheet pinned above the desk, which you read every time; and the archive, which the assistant fetches from when you ask.

Bridge: and some documents need no index for a different reason: you know their exact name.
