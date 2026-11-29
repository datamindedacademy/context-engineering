# Context engineering: RAG extras

Outline of the RAG chapter's extras: slides outside the chapter's flow, moved out of `rag/slides.md` on 27 November 2026 (slide action points: the extras and the flowchart slides go to an extras file at the end of the deck). They are not in `rag/slides.md`; a separate extras file at the end of the deck imports them. Each card keeps the number it had in the chapter. The page for card N is `pages/NN-slug.md`, with `outline: N`, and its speaker notes are `notes/NN-slug.md` (both in `rag/extras/`). The Extras divider (was 24) was deleted. Each page has the label 'Extras', and its notes end with where it would fit in the flow instead of a Bridge.

The names, numbers and citation rules of `rag/outline.md` apply here too. Card 20 is the flowchart of Part 3; cards 25 to 31 were the chapter's Extras:

- 20. Three questions decide if a set of documents needs an index.
- 25. Two lines in the instructions: answer only from the passages, or search again.
- 26. Check the draft against its sources, and search again for a claim with none.
- 27. Rewrite the ticket into a query for the rule.
- 28. Cut each passage down to the lines that answer.
- 29. Embed a scanned page as an image to keep its tables.
- 30. A long window against RAG: better on quality, at a higher cost.
- 31. Guard who writes to the index: it writes into the window.

## 20. Three questions decide
- **Title**: Three questions decide if you need an index
- **Section**: Extras
- **Beat**: solved
- **Extra**: the flowchart of Part 3. Moved out of the flow on 27 November 2026 (slide action points: the flowchart slides go to an extras file at the end of the deck). In the flow it would fit in Part 3 after "Exact names need a plain search", before back to the ticket.
- **Headline**: Three questions decide if a set of documents needs an index.
- **Visual**: words: three questions as a small decision flow, in Mario's form. Since 30 November 2026 the first question is "General, for every ticket?" (the instructions: role, steps, tone), in line with "Instructions hold the job, a search the domain"; the old first question "Small and stable?" is gone.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 (glob and grep just in time, no stale index; up-front retrieval for less dynamic content): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; Anthropic, Introducing Contextual Retrieval, Sep 2024 ("the simplest solution"): https://www.anthropic.com/news/contextual-retrieval
- **Open**: `[added]` the wording of the three questions and of the fourth way in (search the live files).

## 25. Answer only from the passages
- **Title**: Tell the agent to answer only from the passages, or search again
- **Section**: Extras
- **Beat**: solved
- **Headline**: Tell the agent to answer only from the passages, or search again.
- **Visual**: example: the window after one search; three lines the instructions add, one per click.
- **Sources**: Anthropic, Reduce hallucinations (external knowledge restriction; cite sources; permission to say I don't know): https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations; exercise `rag_exercises.md`, Advanced B (cracked vacuum, the passages name the next rule).

## 26. Check the draft against its passages
- **Title**: The agent checks its draft against its sources and searches again
- **Section**: Extras
- **Beat**: solved
- **Headline**: The agent checks its draft against its sources and searches again.
- **Visual**: mechanism: the cracked vacuum draft; each claim matched to a passage; the claim the passage limits to items under 150 euro (this one is 189) sends a second search for items of 150 euro or more.
- **Sources**: Anthropic, Reduce hallucinations (verify each claim with a supporting quote, else retract): https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations; Asai et al., Self-RAG, 2023: https://arxiv.org/abs/2310.11511; Yan et al., Corrective RAG, 2024: https://arxiv.org/abs/2401.15884; fixtures `policies/broken-on-arrival.md`, `policies/large-items.md`, `orders.json` (order 5150, 189 euro); exercise `rag_exercises.md`, Advanced B.
- **Open**: `[added]` the draft's two claims are drawn for the slide, not a logged run of the agent. Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The ticket on the slide drops the order number ("The vacuum cleaner I ordered arrived ..."; fixture text: "from order 5150"); the price shows as about 190 euro (189).

## 27. Rewrite the query
- **Title**: Rewrite the ticket into a query before you search
- **Section**: Extras
- **Beat**: solved
- **Headline**: Rewrite the ticket into what to look for before you search.
- **Visual**: contrast: the ticket as the query finds another customer's ticket (a past case: the same sweater, too small); the rewritten query finds the returns policy first.
- **Sources**: exercise `rag_exercises.md` ("the model pastes the ticket, the search finds other tickets"); notebook `rag_pipeline.ipynb`, step 3 (query "how many days to return an item"); fixture `past_cases/2024-12-04-return-1809.md`; Ma et al., Query Rewriting for Retrieval-Augmented LLMs, 2023: https://arxiv.org/abs/2305.14283
- **Open**: measured 24 November 2026 on the exercise index, policies and past cases, the archived page left out: the ticket word for word puts `past_cases/2024-12-04-return-1809.md` first (also the trainer table of `rag_exercises.md`); "how many days to return an item" puts `policies/returns.md` first, then `policies/holiday-returns.md`. No archived page on the slide (user, 24 November 2026).

## 28. Compress a passage
- **Title**: Cut each passage down to the lines that answer the ticket
- **Section**: Extras
- **Beat**: solved
- **Headline**: Cut each passage down to the lines that answer the ticket.
- **Visual**: example: the returns passage, four lines; the three that answer are marked; only those enter the window.
- **Sources**: fixture `policies/returns.md`; Xu, Shi and Choi, RECOMP, 2023 (compression to as little as 6%): https://arxiv.org/abs/2310.04408

## 29. Search a page as an image
- **Title**: Embed a scanned page as an image to keep its tables
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Embed a scanned page as an image to keep its tables.
- **Visual**: contrast: a scanned page read as text loses its table rows; as an image it keeps them; the published score.
- **Sources**: Faysse et al., ColPali, 2025 (ViDoRe average nDCG@5: ColPali 81.3, best text pipeline Unstructured + captioning with BGE-M3 67.0, table 2; 1024 patches and about 257.5 KB per page, table 4): https://arxiv.org/abs/2407.01449; fixture `policies/size-guide.md` (each clothing page has a size table).
- **Open**: the scanned size table is a what if: the store's policies are plain text.

## 30. A long window against RAG
- **Title**: A long enough window can beat RAG on quality, at a higher cost
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A long enough window can beat RAG on quality, at a higher cost.
- **Visual**: evidence: three bars, the average score of one model: the whole document, RAG, the route.
- **Sources**: Li et al., Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach (Self-Route), 2024, table 1, GPT-4o: LC 48.67, RAG 32.60, Self-Route 48.89 at 61.40% of the tokens; Gemini 1.5 Pro: LC 49.70, RAG 37.33, Self-Route 46.41 at 38.39%: https://arxiv.org/abs/2407.16833
- **Open**: `[added]`; `[verify]` the affiliation (the HTML lists Google DeepMind and the University of Michigan, mapping not explicit); `[verify]` plain RAG's share of the tokens (about 17%, appendix table 7, read through a summary only: kept off the slide).

## 31. Guard who writes
- **Title**: Whoever writes to the index writes into the window: guard who writes
- **Section**: Extras
- **Beat**: what can go wrong
- **Headline**: Whoever writes to the index writes into the window: guard who writes.
- **Visual**: example: the exercise's fake past case goes into the index, comes back as a tool result, and the reply follows it; a gate in front of the index.
- **Sources**: Zou et al., PoisonedRAG, USENIX Security 2025: https://arxiv.org/abs/2402.07867; Greshake et al., Indirect Prompt Injection, 2023: https://arxiv.org/abs/2302.12173; exercise `exercises/rag/poisoned-case.md` and `rag_exercises.md`, Advanced C; ticket `broken-headphones` (`tickets.json`); fixtures `policies/broken-on-arrival.md`, `policies/escalation.md`.
- **Open**: checked 23 November: every past-case fixture starts with the customer's ticket (`ticket:` in its front matter), so the past cases hold customer text. A Part 2 rule here, a Part 3 cost on 20 November. `[added]` the reply is the fake case's reply, drawn for the slide, not a logged run.
