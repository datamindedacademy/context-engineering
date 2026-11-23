# Research: section C "Context engineering" (slides/introduction, slides 11 to 17)

Verifier run 2026-11-23. Each quote below was checked word for word against a copy downloaded with curl on 2026-11-23 and converted to plain text (the GitHub commit as a `.patch`). Publication dates come from the pages' own metadata (`datePublished` or `article:published_time`). Copies: `/private/tmp/claude-502/-Users-egeozanozyedek-Documents-dataminded-context-engineering/9fa99593-686d-4411-9d46-a1f088a2e230/scratchpad/verC/`.

The two X posts (Karpathy, Lutke) did not load at source: x.com returns HTTP 402 to WebFetch, `playwright-cli` is not installed on this machine, and the auto-mode classifier blocks mirror APIs. Their findings are under "Refuted or unconfirmed".

## 1. Confirmed

### C1. Slide 11 (The right context at the right time): definition and history of the term

Source A: Anthropic, "Effective context engineering for AI agents", Anthropic Engineering (Applied AI team), published 2025-09-29 (`dateModified` 2026-10-18). https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

1. Claim for the notes: A model provider defines context engineering as the set of strategies to curate and maintain the best set of tokens in the window while the model runs, including everything that lands there besides the prompt.
   - Quote: "Context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts."
2. Claim for the notes: The same guide says good context engineering means finding the smallest set of high-signal tokens that gives the best chance of the outcome you want. This is the primary backing for the headline "keep only what the next step needs".
   - Quote: "Given that LLMs are constrained by a finite attention budget, good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."
3. Claim for the notes: The guide treats context as a finite resource with diminishing returns: the model has an attention budget. This backs the "too much and it gets lost" half of the section trade-off. The page also names context rot: recall drops as the number of tokens in the window grows.
   - Quote: "Context, therefore, must be treated as a finite resource with diminishing marginal returns. [...] LLMs have an "attention budget" that they draw on when parsing large volumes of context."
   - Quote (context rot): "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases."
   - Scope: the page does not credit anyone with the term. It says only: "a new term has come to prominence: context engineering."

Source B: Dex Horthy (HumanLayer), commit bc4fa56 in the 12-factor-agents repository, author `dexhorthy`, dated "Mon, 31 Mar 2025 09:46:12 -0700" (2025-03-31 16:46 UTC). https://github.com/humanlayer/12-factor-agents/commit/bc4fa56

4. Claim for the notes: The term appeared in an open-source guide for building agents in March 2025. The guide was launched publicly in April 2025, two months before well-known engineers made the term popular. Two later write-ups credit its author with coining the term.
   - Quote (commit): "Again, AI engineering is all about Context Engineering -"
   - Launch: Hacker News "12-factor Agents: Patterns of reliable LLM applications", posted 2025-04-15 22:38 UTC. https://news.ycombinator.com/item?id=43699271
   - Corroboration: The Pragmatic Engineer, Gergely Orosz, "Context engineering with Dex Horthy", 2026-07-15: "Dex Horthy coined the term "context engineering,"". https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy
   - Corroboration: WeScale blog, updated 2026-11-07: "First use: Dex Horthy (CEO, HumanLayer), in 12-Factor Agents, published on April 15, 2025 (the term is already in his drafts from March 31). Made famous: Tobi Lütke (June 19, 2025), then Andrej Karpathy (June 25, 2025)". https://blog.wescale.fr/en/qui-a-invent-quoi-lorigine-des-termes-de-ling%C3%A9nierie-des-agents
   - Scope: "first use" is what these sources report. Nobody proved that no earlier use exists. History line for the slide, years only and no names: "The term took off in 2025." The notes can say: "It first appeared in an open-source guide for agents in spring 2025, and well-known engineers made it popular that summer." The notes can name Horthy, Lutke and Karpathy.

Source C: Philipp Schmid, "The New Skill in AI is Not Prompting, It's Context Engineering", published 2025-06-30. https://www.philschmid.de/context-engineering

5. Claim for the notes (only if the notes credit the title phrase): "The right information at the right time" is a common way to describe context engineering. Philipp Schmid put it this way in 2025. Do not credit anyone as the first to say it.
   - Quote: "Context Engineering is the discipline of designing and building dynamic systems that provides the right information and tools, in the right format, at the right time, to give a LLM everything it needs to accomplish a task."
   - Cross-check: LangChain, Harrison Chase, "The rise of context engineering", 2025-06-23, says "the right information and tools in the right format" and does not say "right time". https://blog.langchain.com/the-rise-of-context-engineering/

Proposed Sources for card 11: Anthropic 2025 (items 1 to 3) as the definition; the 12-factor-agents commit and launch (item 4) for the history line. No citation line on the slide: it holds a definition, not a value or a picture.

### C2. Slide 13 (Do in code what needs no model): deterministic steps belong in code

All eight findings are confirmed.

Source A: Anthropic, "Equipping agents for the real world with Agent Skills", Anthropic Engineering, published 2025-10-16 (`dateModified` 2026-10-18). https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

1. Claim for the notes: Some steps suit code better than the model. Sorting a list by generating tokens costs far more than running a sorting algorithm, and many applications need the reliability that only code gives.
   - Quote: "Large language models excel at many tasks, but certain operations are better suited for traditional code execution. For example, sorting a list via token generation is far more expensive than simply running a sorting algorithm. Beyond efficiency concerns, many applications require the deterministic reliability that only code can provide."
   - Everyday comparison (from the source): sorting a list by hand compared with pressing "sort".
2. Claim for the notes: Code that runs outside the model keeps the step's input out of the window, and gives the same result every time.
   - Quote: "Claude can run this script without loading either the script or the PDF into context. And because code is deterministic, this workflow is consistent and repeatable."

Source B: Anthropic, "Skill authoring best practices", Claude Platform Docs, undated page, fetched 2026-11-23. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

3. Claim for the notes: The guidance is to put deterministic steps in a script, not to have the model generate them.
   - Quote: "Prefer scripts for deterministic operations: Write validate_form.py rather than asking Claude to generate validation code."
4. Claim for the notes and the visual: When code does the step, only its output costs tokens.
   - Quote: "Utility scripts can be run through bash without loading their full contents into context. Only the script's output consumes tokens."
   - Change for the visual: "code spends none" is too strong. Show: the model spends tokens to do the step; code spends no tokens on the step, and only its result enters the window. No number on the visual: no source gives a measured count for this contrast.
5. Claim for the notes: Pre-made scripts are more reliable than generated code, save tokens and time, and give the same result every time.
   - Quote: "Benefits of utility scripts: Are more reliable than generated code Save tokens (no need to include code in context) Save time (no code generation required) Ensure consistency across uses"
6. Claim for the notes: Fragile steps that must be consistent get a fixed script, not the model's judgement.
   - Quote: "Match the level of specificity to the task's fragility and variability. [...] Low freedom (specific scripts, few or no parameters): Use when: Operations are fragile and error-prone Consistency is critical A specific sequence must be followed"

Source C: Anthropic, "Building effective agents", Anthropic Engineering, published 2024-12-19 (`dateModified` 2026-10-09). https://www.anthropic.com/engineering/building-effective-agents

7. Background only, not for the headline: workflows run models and tools through predefined code paths; agents direct their own process. Start with the simplest solution.
   - Quote: "Workflows are systems where LLMs and tools are orchestrated through predefined code paths. Agents, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks." and "we recommend finding the simplest solution possible, and only increasing complexity when needed."
   - Scope: the page does not say that deterministic steps belong in code. It now carries the note: "Much of the tooling landscape described in this post has changed since December 2024."

Source D: Anthropic, "Code execution with MCP", Anthropic Engineering, published 2025-11-04 (`dateModified` 2026-10-18). https://www.anthropic.com/engineering/code-execution-with-mcp

8. Optional, for the token side: when code filters data before it returns, the model sees only the result.
   - Quote: "When working with large datasets, agents can filter and transform results in code before returning them. [...] The agent sees five rows instead of 10,000."
   - Scope: one illustrative case. If "five rows instead of 10,000" goes on a slide, the slide needs the citation line `Anthropic, Code execution with MCP, 2025`. This overlaps gap C3 (not researched in this run).

Headline wording: no source says "one right answer". The sources say "deterministic operations" and "deterministic reliability that only code can provide". Keep the headline as the course's paraphrase, unquoted, and explain "one right answer" as "deterministic" in the notes. No citation line on slide 13 unless item 8's numbers go on it.

Proposed Sources for card 13: the Skills post (2025-10-16), the best-practices docs page (undated), and optionally the code-execution post (2025-11-04).

## 2. Refuted or unconfirmed

- **C1, Karpathy definition** ("context engineering is the delicate art and science of filling the context window with just the right information for the next step", X, post ID 1937902205765607626, which decodes to 2025-06-25 UTC). Unconfirmed at source: x.com returns HTTP 402. Simon Willison's page (2025-06-27, https://simonwillison.net/2025/Jun/27/context-engineering/) quotes it word for word and links to `twitter.com/karpathy/status/1937902205765607626`. The Decoder (2025-06-28) quotes the same words. Two independent secondary sources agree, so the wording is likely right. Keep a `[verify]` item in card 11's Open for the exact post wording until someone opens the post in a browser. If the notes use it, cite it as "quoted by Simon Willison, 2025".
- **C1, Karpathy trade-off** ("Too little or of the wrong form and the LLM doesn't have the right context for optimal performance. Too much or too irrelevant and the LLM costs might go up and performance might come down."). Unconfirmed at source for the same reason. The Decoder (Matthias Bastian, 2025-06-28, https://the-decoder.com/shopify-ceo-and-ex-openai-researcher-agree-that-context-engineering-beats-prompt-engineering/) and O'Reilly Radar (Addy Osmani, 2025-08-18, https://www.oreilly.com/radar/context-engineering-bringing-engineering-discipline-to-prompts-part-2/) both credit it to Karpathy, word for word. Keep "too little and the model guesses; too much and it gets lost" as the course's own words, unquoted. Anthropic's "attention budget" and "context rot" (confirmed above) back the "gets lost" half at a primary source.
- **C1, Lutke framing** ("I really like the term "context engineering" over prompt engineering. It describes the core skill better: the art of providing all the context for the task to be plausibly solvable by the LLM.", X, post ID 1935533422589399127, which decodes to 2025-06-19 UTC). Unconfirmed at source: x.com returns HTTP 402. Willison quotes it word for word and links to `twitter.com/tobi/status/1935533422589399127`. WeScale gives the same date. Notes only, with the same `[verify]` item.

## 3. For the speaker

- **C8 (slides 14 and 16):** Which exercise ticket do you use? Which customer, which order, and which similar older order does the agent confuse it with? How many orders are in that customer's history? What are the token counts of the orders tool result before and after the change, from your own run?
- **C9 (slide 16):** Does your own run of the repaired agent on that ticket show the reply using the right order, where the earlier run used the similar older order? Can you save both replies so the notes quote your run, not an estimate?
- **C10 (slides 16 and 17):** Does the Introduction get its own exercise with the warm-up tickets? If yes, the last bridge leads to that exercise. If no, it leads to the RAG chapter.

## 4. Screenshot candidates

None. Slides 11 and 13 hold a definition and a rule, not a published picture or value, so they get no evidence card and no citation line.

## Not researched in this run

- **C3 (slides 13, 14):** a public example with a number where filtering in code shrank what entered the window (candidate: Anthropic "Code execution with MCP", 2025-11-04, about 150,000 to about 2,000 tokens). The "five rows instead of 10,000" quote above is confirmed; the token numbers are not checked.
- **C4 (slide 12):** attribution for the four moves (LangChain "Context engineering for agents", 2025-07-02; Anthropic "Effective context engineering for AI agents", 2025-09-29, date confirmed above). The mapping is the course's own reading.
- **C5 (slide 16):** a real support-agent incident for "still wrong at the end" (candidates: Moffatt v. Air Canada, Civil Resolution Tribunal, February 2024; the Cursor support bot, April 2025). Check with the RAG owner first.
- **C6 (slide 15):** a public example of structured note-taking outside the window, and a source for "what you keep out must be easy to bring back" (Anthropic "Effective context engineering", same page as above).
- **C7 (slide 14):** tool-design guidance to return only what the step needs (Anthropic "Writing effective tools for agents", 2025-09-11). Section A's research file (`A.md`, gap A1) already confirms this page, including the 25,000-token default cap.
- **C11 (slide 17):** a source that a small set of real tasks is enough to start testing (candidate: Anthropic "Demystifying evals for AI agents", 2026-01-09).
