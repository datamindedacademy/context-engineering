~1.5 min. The search compares the query with the chunks. So what you search with decides what comes back. The easiest query is the ticket itself: the customer's message, word for word.

[click] In the exercise, the ticket as the query finds other tickets. The first result is a past case: another customer with the same merino sweater, also too small. Of course: a customer's message looks most like another customer's message, not like a policy. (Exercise: `rag_exercises.md`, "Repair the tool" and the trainer table "What the search does"; fixture: `past_cases/2024-12-04-return-1809.md`.)

[click] Rewrite the ticket into what to look for: the rule you need, in the words of the page that holds it. "How many days to return an item" brings the returns policy to the top: a rule now, not a ticket. (Measured on the exercise index on 24 November 2026, policies and past cases: `policies/returns.md` first, `policies/holiday-returns.md` second.) In an agent nobody types this query: the model writes it, as the input of the tool call. (Exercise notebook, step 3: "Search with a question, not with the ticket".)

[click] So the place to ask for a good query is the tool's description: the model reads it before every call. Tell it to ask for the rule and not to paste the ticket. One research team trained a small model only to rewrite queries before the search, and reported better answers on question answering tasks (Ma et al., Query Rewriting for Retrieval-Augmented Large Language Models, 2023: https://arxiv.org/abs/2305.14283). With an agent, the model that writes the reply also writes the query, so a sentence in the description is usually enough. A ticket that needs two rules can become two queries.

Like a library: you do not hand the librarian your whole story, you ask for the shelf.

Where it fits, if you bring it into the flow: in Part 2, after the embedding slide, or as a rule in Part 3 next to the tool's description.
