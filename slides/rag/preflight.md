# RAG: pre-flight

Written 2026-11-20 by the pre-flight reader. Sources: `slides/COURSE-BRIEF.md` (brief), `slides/RUNNING-EXAMPLE.md` (example), `.claude/course-rework.md` (profile), `slides/rag/outline.md` header and map (outline), `slides/skills/story.md` (Skills precedent), the dry-run transcript of 18 November 2026 (transcript, line numbers of the file). The dry run did not reach RAG (transcript 233: "We don't have time"), so no transcript line reviews a RAG slide; the lines below are those that name RAG or apply to every technology chapter.

## 1. Decided

**The room and the place in the course**
- Data engineers who know agent, harness and tool from the precursor course (brief, The room).
- RAG is the first technology chapter, right after the Introduction, on the first half day (brief, The course; `slides/slides.md` order: Introduction, RAG, MCP, Recap, Skills, Subagents).
- Goal of the course for the room: choose and build the right method, and know when a method is the wrong choice (brief, The room).
- No fixed minutes: every slide earns its place; cut rather than pad (brief, The course).

**The pattern**
- Five parts: Problem, The solution, How to design a good one, When to use it or not, Summary (brief, narrative pattern; decided 20 November for all four technology chapters).
- The Solution opens with a goal slide (GOAL and TRADE-OFF), then why it exists (the issue it solved, in the creators' words, as a real screenshot), a short history (years, a few points), then how it works as theory (brief).
- Design: a few practical rules, merged, phrased as tips from the creators (brief).
- When to use: where RAG fits and where another place is better; risks in one line where they are small (brief).
- Summary: at most three takeaway lines and the four moves with RAG's moves lit; no example (brief; transcript 175 to 177).
- No remember slide per section; no hand-off to the next chapter; no links between chapters on the slides (brief).
- Links back to the Introduction come later, across all chapters at once; this rework does not add them (brief, The focus).
- "The right context at the right time" comes back in this chapter (brief, feedback log; transcript 275 to 279).
- Evaluation: mentioned once at most, the easiest test of RAG; depth in later courses (brief; transcript 147, 215).
- Keep a simple concept simple; history is context, not a lecture (brief, The presenters).

**The running example**
- The store's support agent, hypothetical, in every chapter since 19 November (example; brief).
- Only in the Problem, plus at most one theory slide that shows a generic form beside the example's form; generic labels elsewhere (brief).
- The agent has, when RAG starts: the bare loop, the tool that reads the orders, and the case notes (example, chain of problems, RAG row "Plus the case notes").
- The problem, word for word: "The answer to a rule question is in the policies, and the answer to "how did we handle this before?" is in the past cases. The model has seen neither." (example, RAG row).
- The obvious fix, word for word: "Paste the policies into the instructions: they do not fit, and they change." (example).
- The method, word for word: "Retrieval over the policies and the past cases, as a tool that returns only the relevant passages, each with its source." (example).
- "Still wrong at the end" (the agent knows the rule but not the facts of the order, and it cannot act) is background for the presenters only: no hand-off (example; brief).
- Terms word for word from the example: policies, past cases, case notes, ticket, reply, resolution, instructions, budget (the window, never money), context window, tool result (example, Terms; brief).
- "Policies and procedures are different things. RAG brings in policies. Skills bring in procedures." (example).
- Transcript support for the problem: the model is frozen in time and does not have your context (transcript 255); "you don't have your knowledge, you create a tool to get your knowledge" (transcript 111); RAG is a tool, so its description and an efficient output matter (transcript 260).

**Evidence, names and citations**
- Citation line only on a slide with a picture from a source or a specific value or measure; other sourced claims keep their source in the card and the notes (brief; profile, House rules; transcript 29 to 33).
- Vendor and product names: on the why and history slides only; generic labels elsewhere (brief).
- Sourced numbers that are not the point of a slide: in the notes only (brief; transcript 64 on numbers that "come out of left field").
- Screenshots cropped to the sentence the room must read (brief).
- One everyday comparison per idea, spoken in the notes; drawn only when the presenters ask (brief).
- Sources the current chapter already uses (to re-verify in step 2): Lewis et al. 2020 (RAG paper), Anthropic contextual retrieval 2024, Yan et al. CRAG 2024, Asai et al. Self-RAG 2023, Faysse et al. ColPali 2025, Zou et al. PoisonedRAG 2025 (outline, Names).

## 2. Changed since the last RAG session

Last RAG commit: d1995b3, 2026-11-18 (layout split only). The story dates from 2026-11-17 and 18, before the brief and the new example.

- `slides/RUNNING-EXAMPLE.md`, uncommitted, 19 November: the trip planner became the store's support agent (`git diff`: 53 lines in, 54 out). Breaks in RAG:
  - All 16 pages or notes name the trip planner or the traveller (grep).
  - The two questions (visa to Japan, Lisbon itinerary), the invented documents (two passports, the saved guide, the trip files), the near miss as the old passport, the castle card (outline, The running example).
  - The tool `search_travel_documents(query)` and the `RagPipe` label "travel documents" (outline, Names and The anchor).
  - The trip request and itinerary cards on 5, 15 and 16, the kit row on 1 and 15, the "what if" pill on 1 (outline).
  - The lexicon in the header Names (traveller, trip request, itinerary, shortlist, trip file, provider, travel documents) (outline).
- `slides/COURSE-BRIEF.md`, new, untracked, 20 November. Breaks in RAG:
  - The section shape (The problem, The core idea, Five knobs, In the agent, Course close) and the beats with one remember slide (outline, Section shape).
  - The example running through every slide (the "Both questions run through the chapter" table) (outline).
  - Slide 16 as the course close, and the minutes table (about 25 minutes) (outline).
  - The goal and trade-off live only in the notes of 2; the pattern wants a goal slide (outline, The story; brief).
  - No why or history slide; no When to use part (outline map).
- Chapter order, commit 010a5df, 18 November: RAG moved from last chapter to right after the Introduction. The header and divider were not updated:
  - "What the agent already has" lists the shortlist, trip file, planning skill, subagents and MCP servers; RAG now starts with the order tool and the case notes only (outline; example).
  - Slide 13 draws the MCP servers and a skill; 14 notes call back to the MCP chapter; header Names allow "MCP server, skill, subagent" (outline; grep of pages and notes 01, 02, 08, 11, 13, 14, 15, 16).
  - `slides/parts/06-rag.md` notes: "Chapter 5: RAG, the last chapter", "arrives from the MCP chapter", 25 minutes, and a Bridge line (divider).
- `.claude/course-rework.md`, uncommitted, 19 November: the citation rule narrowed to pictures and specific values. Lines to check on 3 (Lewis), 7, 9 (contextual retrieval, CRAG), 11 (prompting guide, ColPali), 12 (Self-RAG); lines on 2, 10 and 14 carry values (profile; pages).
- `slides/rag/history.md`: untracked, holds the per-slide history from the split (git status).
- The Introduction still uses the trip planner (22 pages or notes) although the example file says the support agent starts there (grep; example, Introduction row).

## 3. The current chapter against the pattern

| Slide | Today | Pattern part | Fit |
| --- | --- | --- | --- |
| 1 | Two questions the trip planner can't answer | Problem | Keeps its job; new example: a rule question (policies) and "how did we handle this before?" (past cases). |
| 2 | Why not put it all in | Problem | Keeps its job as the obvious fix and why it fails ("paste the policies into the instructions"); the goal and trade-off leave its notes for a goal slide. |
| 3 | The core idea is easy | Solution, how it works | Fits as theory; the Lewis paper can feed the history slide. |
| 4 | The retriever searches by meaning | Solution, how it works | Fits as theory; drop the passport points. |
| 5 | A useful version is hard | Solution or Design (bridge) | Today runs the example through the plain pipeline; must become generic or go. |
| 6 | Five knobs | Design (the map) | Fits as the map of the design tips, if the knobs stay. |
| 7 | Knob 1, make the documents easy to search | Design | Tip; generic labels instead of the castle card. |
| 8 | Knob 2, search in the right direction | Design | Tip; generic labels. |
| 9 | Knob 3, keep only the relevant passages | Design | Tip; generic labels. |
| 10 | Fewer failed retrievals | Design (evidence) | Published figure with values: fits, keeps its citation line. |
| 11 | Knob 4, give the generator the right goal | Design | Tip; the passport scan must change. |
| 12 | Knob 5, check the answer | Design | Tip; bends into the agent loop. |
| 13 | The agent decides when to search | Solution (the method "as a tool") or When to use | Needed: the example's method is a tool; today draws MCP servers and a skill the agent does not have yet. |
| 14 | Five texts among millions | When to use (risks) | Fits as the risk; its size (own slide or one line) is open. |
| 15 | The two questions, answered | No place | Example outside the Problem; cut, or becomes the one side-by-side slide. |
| 16 | Right information, right time, right amount | Summary (in shape) | A course close with the itinerary card; needs RAG's takeaways and the four moves lit, no example. |

What the pattern needs that the chapter lacks:
- A goal slide that opens the Solution (GOAL and TRADE-OFF), with the four moves (Skills did this on its goal slide: story.md).
- A why slide: the issue RAG solved at the time, in the creators' words, as a real screenshot.
- A short history slide (years only): created in one paper, now used by many.
- The one side-by-side slide: a generic form beside the support agent's form.
- A When to use it or not part: where RAG fits, where another place is better (cut draft R-41 "plain search is enough for small, structured sources such as code" and the note on 2 "for a small set of documents, putting it all in is still the right call" are material).
- The one mention of evaluation (today one line in the notes of knob 3: "a small set of questions with known answers").

## 4. Still open

1. **The Problem: one question or two?**
   - a. Both, as the example row says: a rule question (policies) and "how did we handle this before?" (past cases).
   - b. Policies only on the slides; past cases one sentence in the notes.
   - c. One ticket that needs both a policy and a past case.
2. **How deep is Design?** The brief says "a few practical rules, merged"; today it is a map plus five knob slides plus evidence (7 slides).
   - a. Keep the five knobs, generic, one slide each, with the map and the evidence slide.
   - b. Merge to about three tips (make the documents easy to search; search wide, then keep only the relevant passages; return each passage with its source), plus the evidence slide.
   - c. Knobs 1 to 3 as Design; knobs 4 and 5 move to the agent part.
3. **Where does "the search is a tool the agent calls" (13) sit?**
   - a. In the Solution, as the last theory slide (the method in the example is "as a tool").
   - b. In Design, as the last tip (the agent decides when to search and checks the answer).
   - c. In When to use: a fixed pipeline against an agent that searches.
4. **What goes in When to use it or not, and how big is poisoning?**
   - a. Small or stable documents: put them in the window or the instructions; exact or structured data: keyword search, file search or a metadata filter before the semantic search (transcript 271, the presenters' own practice: `[speaker]`).
   - b. Poisoning keeps its own slide (it has a published value).
   - c. Poisoning becomes one line in the When to use part (brief: "risks in one line where they are small").
5. **Which of the four moves light up for RAG?**
   - a. Load it just in time only.
   - b. Load it just in time and write it outside (the past cases are case notes written outside the window).
   - c. Load it just in time and shrink it (only the relevant passages enter); transcript 87 to 96: a technology can serve more than one move.
6. **Which slide carries the one side-by-side, and what happens to slide 15?**
   - a. The pipeline (3): generic on the left, the support agent's search over the policies and past cases on the right; cut 15.
   - b. The tool and its result: a generic search tool beside the agent's tool returning a policy passage with its source; cut 15.
   - c. Slide 15 becomes the side-by-side: a ticket answered with its sources.

## 5. Conflicts

- **Outline header against the brief**: section shape, beats with a remember slide, the course close on 16, the minutes table, the example through every slide, names that allow "MCP server, skill, subagent" and a slide (13) that links to MCP, Skills and Subagents. The brief is later (20 November) and decided by the presenters.
- **Outline header against the brief on names**: the header allows vendor names only in the citation line and the one evidence screenshot; the brief allows them on the why and history slides too.
- **Outline header against the new citation rule**: the header lists citation lines on 3, 7, 9, 11 and 12; the profile and brief allow a line only with a picture or a specific value.
- **Outline spine against the brief**: the header follows "the speaker's own RAG architecture deck" (two challenges, five knobs, one slide per knob); the brief asks for a few merged tips and "keep a simple concept simple". Open point 2.
- **Profile against the example file and the brief**: the profile's House rules still say "The running example is the trip planner"; the example file and the brief say the support agent.
- **Divider against the deck order and the brief**: `parts/06-rag.md` says RAG is chapter 5 and the last chapter, that the agent arrives from MCP, gives 25 minutes and a Bridge line; `slides.md` puts RAG second, and the brief forbids hand-offs. The divider notes need an update when the user asks (profile: divider notes only on request).
- **Example file against the Introduction**: the example file says the support agent starts in the Introduction; the Introduction still uses the trip planner. RAG's Problem starts from the agent "as the previous chapter left it".
- **Transcript against the brief**:
  - Transcript 233 says "Day 2 is MCP and RAG"; the brief and `slides.md` put RAG on day 1. The brief is later.
  - Transcript 111 and 248 to 253 (natural evolution, "why was that not enough", RAG then MCP then Skills as one chain) against the brief: each technology solves its own problem, no links on the slides.
  - Transcript 215 and 279 ("in every section say something about benchmarking", "every time") against the brief: evaluation once per chapter at most, no refrain.
  - Transcript 46 to 48 and 66 (stick to the example, swing between example and principle) against the brief: the example only in the Problem plus one side-by-side slide. Transcript 103 to 111 and 239 to 241 support the brief.


## Sources

Method: every page was opened on 2026-11-20 (arXiv abstract pages and PDFs, Anthropic pages, OpenAI docs) and text was copied from the page source. All quotes are word for word. Items marked UNCONFIRMED could not be opened or checked.

### 1. Why RAG exists

1. Claim: Pre-trained models store knowledge in their parameters, cannot easily expand or revise it, cannot show where an answer came from, and may hallucinate. Retrieval fixes this because the knowledge can be edited directly.
   - Quote (Introduction, PDF): "They cannot easily expand or revise their memory, can't straightforwardly provide insight into their predictions, and may produce "hallucinations" [38]. Hybrid models that combine parametric memory with non-parametric (i.e., retrieval-based) memories [20, 26, 48] can address some of these issues because knowledge can be directly revised and expanded, and accessed knowledge can be inspected and interpreted."
   - URL: https://arxiv.org/pdf/2005.11401 (abstract: https://arxiv.org/abs/2005.11401)
   - Publisher: Lewis et al., Facebook AI Research / UCL / NYU, NeurIPS 2020 (arXiv 22 May 2020).

2. Claim: The abstract states the same problem: limited access to knowledge, no provenance, no way to update.
   - Quote (abstract): "However, their ability to access and precisely manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind task-specific architectures. Additionally, providing provenance for their decisions and updating their world knowledge remain open research problems."
   - URL: https://arxiv.org/abs/2005.11401
   - Publisher: Lewis et al., 2020.

3. Claim: REALM states the cost side. Knowledge in weights means ever-larger models.
   - Quote: "However, this knowledge is stored implicitly in the parameters of a neural network, requiring ever-larger networks to cover more facts."
   - URL: https://arxiv.org/abs/2002.08909
   - Publisher: Guu et al., Google Research, 2020.

4. Claim: A later paper names "lack of up-to-date knowledge and hallucination" as the two limits RAG mitigates.
   - Quote: "Despite their success, they also have inherent limitations such as a lack of up-to-date knowledge and hallucination. Retrieval-Augmented Generation (RAG) is a state-of-the-art technique to mitigate these limitations."
   - URL: https://arxiv.org/abs/2402.07867
   - Publisher: Zou et al. (PoisonedRAG), arXiv 2024, USENIX Security 2025.

5. Claim: Anthropic defines RAG for practitioners.
   - Quote: "Developers typically enhance an AI model's knowledge using Retrieval-Augmented Generation (RAG). RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt, significantly enhancing the model's response."
   - URL: https://www.anthropic.com/news/contextual-retrieval
   - Publisher: Anthropic, 19 Sep 2024.

Note: the exact phrase "cost of retraining" does not appear in the Lewis abstract or introduction. The closest primary wording is "requiring ever-larger networks" (REALM) and "knowledge can be directly revised and expanded" (Lewis). Lewis section text near line 936 of the PDF text also says the index can be swapped "without requiring any retraining" (seen in the PDF text, context line not copied in full: UNCONFIRMED as a clean quote).

### 2. Short history (years only)

- 2020: REALM (Guu et al., Google, Feb 2020) pre-trains a model with a retriever over Wikipedia. Quote: "we augment language model pre-training with a latent knowledge retriever, which allows the model to retrieve and attend over documents from a large corpus such as Wikipedia". https://arxiv.org/abs/2002.08909
- 2020: Dense Passage Retrieval (Karpukhin et al., Facebook AI, Apr 2020). Quote: "our dense retriever outperforms a strong Lucene-BM25 system largely by 9%-19% absolute in terms of top-20 passage retrieval accuracy". https://arxiv.org/abs/2004.04906
- 2020: The RAG paper (Lewis et al., May 2020, NeurIPS 2020) names the method. Quote: "We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG) -- models which combine pre-trained parametric and non-parametric memory for language generation." https://arxiv.org/abs/2005.11401
- 2023: RAG becomes common practice and gets a survey. Quote: "Retrieval-Augmented Generation (RAG) has emerged as a promising solution by incorporating knowledge from external databases." (Gao et al., Tongji / Fudan, Dec 2023) https://arxiv.org/abs/2312.10997
- 2023: Retrieval on demand. Self-RAG (Asai et al., Oct 2023). Quote: "indiscriminately retrieving and incorporating a fixed number of retrieved passages, regardless of whether retrieval is necessary, or passages are relevant, diminishes LM versatility"; and "trains a single arbitrary LM that adaptively retrieves passages on-demand". https://arxiv.org/abs/2310.11511
- 2024 to 2025: Retrieval as a tool the agent calls. Anthropic, "Building effective agents" (Dec 2024; date not re-checked on page: UNCONFIRMED): "The basic building block of agentic systems is an LLM enhanced with augmentations such as retrieval, tools, and memory. Our current models can actively use these capabilities—generating their own search queries, selecting appropriate tools, and determining what information to retain." https://www.anthropic.com/engineering/building-effective-agents
- 2025: Anthropic, "Effective context engineering for AI agents" (page date not captured: UNCONFIRMED, published 2025 by my knowledge). Quote: "Today, many AI-native applications employ some form of embedding-based pre-inference time retrieval to surface important context for the agent to reason over. As the field transitions to more agentic approaches, we increasingly see teams augmenting these retrieval systems with "just in time" context strategies." https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- 2025: Agentic RAG survey (Singh et al., Jan 2025). Quote: "Agentic Retrieval-Augmented Generation (Agentic RAG) transcends these limitations by embedding autonomous AI agents into the RAG pipeline." https://arxiv.org/abs/2501.09136

Suggested four points: 2020 (REALM, DPR, RAG), 2023 (common practice, Self-RAG retrieves on demand), 2024 (retrieval is one tool of an augmented LLM; Contextual Retrieval), 2025 (agentic RAG, just-in-time search).

### 3. Guidance on building a good RAG system

All from Anthropic, "Introducing Contextual Retrieval", 19 Sep 2024, https://www.anthropic.com/news/contextual-retrieval unless stated.

1. Chunking loses context. Quote: "The problem is that traditional RAG solutions remove context when encoding information, which often results in the system failing to retrieve the relevant information from the knowledge base." And: "In traditional RAG, documents are typically split into smaller chunks for efficient retrieval. While this approach works well for many applications, it can lead to problems when individual chunks lack sufficient context."
2. Chunk choices matter. Quote: "Consider how you split your documents into chunks. The choice of chunk size, chunk boundary, and chunk overlap can affect retrieval performance".
3. Hybrid search. Quote: "While embedding models excel at capturing semantic relationships, they can miss crucial exact matches. Fortunately, there's an older technique that can assist in these situations. BM25 (Best Matching 25) is a ranking function that uses lexical matching to find precise word or phrase matches. It's particularly effective for queries that include unique identifiers or technical terms." Conclusion list: "Embeddings+BM25 is better than embeddings on their own;"
4. Contextual retrieval number. Quote: "This method can reduce the number of failed retrievals by 49% and, when combined with reranking, by 67%." Detail: "Combining Contextual Embeddings and Contextual BM25 reduced the top-20-chunk retrieval failure rate by 49% (5.7% → 2.9%)."
5. Reranking. Quote: "Reranking is a commonly used filtering technique to ensure that only the most relevant chunks are passed to the model. Reranking provides better responses and reduces cost and latency because the model is processing less information." Number: "Reranked Contextual Embedding and Contextual BM25 reduced the top-20-chunk retrieval failure rate by 67% (5.7% → 1.9%)." Setup: top 150 retrieved, top 20 kept. Cost note: "Because reranking adds an extra step at runtime, it inevitably adds a small amount of latency".
6. How many chunks. Quote: "Adding more chunks into the context window increases the chances that you include the relevant information. However, more information can be distracting for models so there's a limit to this. We tried delivering 5, 10, and 20 chunks, and found using 20 to be the most performant of these options".
7. Evaluation of retrieval. Anthropic: the page has a heading "Always run evals:" (the body text under it in the page source is about passing contextualized chunks; the heading is the only eval advice). Better primary source: Ragas (Es et al., 2023). Quote: "Evaluating RAG architectures is, however, challenging because there are several dimensions to consider: the ability of the retrieval system to identify relevant and focused context passages, the ability of the LLM to exploit such passages in a faithful way, or the quality of the generation itself." https://arxiv.org/abs/2309.15217 (arXiv, Sep 2023; Ragas authors are from Exploding Gradients, Cardiff Univ., AMPLYFI).
8. A second provider's defaults (OpenAI, Retrieval guide, current docs, year not shown on page): hybrid search is a setting. Quote: "(hybrid_search.embedding_weight) and hybrid_search.text_weight (rrf_text_weight) to control how reciprocal rank fusion balances semantic embedding matches vs. sparse keyword matches." Chunk settings in the same page code sample: "max_chunk_size_tokens: 1200", "chunk_overlap_tokens: 200". The page text I copied did not show a statement that these are the defaults (UNCONFIRMED as defaults). https://platform.openai.com/docs/guides/retrieval

### 4. When RAG is wrong or not needed

1. Small knowledge: put it in the prompt. Quote: "Sometimes the simplest solution is the best. If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include the entire knowledge base in the prompt that you give the model, with no need for RAG or similar methods." https://www.anthropic.com/news/contextual-retrieval (Anthropic, 2024). The page links prompt caching as the way to keep this cheap.
2. Long context can beat RAG on quality; RAG wins on cost. Quote: "Results reveal that when resourced sufficiently, LC consistently outperforms RAG in terms of average performance. However, RAG's significantly lower cost remains a distinct advantage." Also: "we propose Self-Route, a simple yet effective method that routes queries to RAG or LC based on model self-reflection." https://arxiv.org/abs/2407.16833 (Li et al., Google DeepMind and Univ. of Michigan, 2024; affiliation from my knowledge, not checked on page: UNCONFIRMED).
3. Do not retrieve when retrieval is not needed. Quote (Self-RAG): "indiscriminately retrieving and incorporating a fixed number of retrieved passages, regardless of whether retrieval is necessary, or passages are relevant, diminishes LM versatility or can lead to unhelpful response generation." https://arxiv.org/abs/2310.11511 (Asai et al., 2023).
4. Simplest thing first. Quote: "For many applications, however, optimizing single LLM calls with retrieval and in-context examples is usually enough." and "'do the simplest thing that works' will likely remain our best advice for teams building agents on top of Claude." https://www.anthropic.com/engineering/building-effective-agents and https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (Anthropic).
5. Index-free search instead of a vector index. Quote: "CLAUDE.md files are naively dropped into context up front, while primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time, effectively bypassing the issues of stale indexing and complex syntax trees." https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (Anthropic, 2025). Same page: "The hybrid strategy might be better suited for contexts with less dynamic content, such as legal or finance work."
6. Structured data that a query answers better: NO primary source found. The nearest is the same Anthropic page: an agent "can write targeted queries, store results, and leverage Bash commands like head and tail to analyze large volumes of data without ever loading the full data objects into context." This is about querying, not a statement that RAG is wrong for structured data. Treat the structured-data claim as unsupported by a primary source.

### 5. Published security issues specific to RAG

1. PoisonedRAG (knowledge poisoning). Claim: an attacker who injects a few texts into the knowledge database can steer the answer to a chosen question.
   - Quote (abstract): "Our results show PoisonedRAG could achieve a 90% attack success rate when injecting five malicious texts for each target question into a knowledge database with millions of texts. We also evaluate several defenses and our results show they are insufficient to defend against PoisonedRAG, highlighting the need for new defenses."
   - Detail (introduction, PDF): "on the NQ dataset, we find that PoisonedRAG could achieve a 97% ASR by injecting 5 malicious texts for each target question into a knowledge database (with 2,681,468 clean texts) in the black-box setting."
   - URL: https://arxiv.org/abs/2402.07867
   - Publisher: Zou, Geng, Wang, Jia; arXiv Feb 2024; "to appear in USENIX Security Symposium 2025".
2. Indirect prompt injection through retrieved data. Claim: instructions hidden in data that the application retrieves act on the model as if they came from the user.
   - Quote: "We reveal new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (without a direct interface) exploit LLM-integrated applications by strategically injecting prompts into data likely to be retrieved." And: "We show how processing retrieved prompts can act as arbitrary code execution, manipulate the application's functionality, and control how and if other APIs are called."
   - Number: none in the abstract. They demonstrate it on Bing Chat (GPT-4) and code-completion engines.
   - URL: https://arxiv.org/abs/2302.12173
   - Publisher: Greshake et al. (CISPA and others), arXiv Feb 2023.

## Could change the story

1. Retrieval may not need a vector index at all. Anthropic (2025) says Claude Code uses glob and grep "just-in-time" and so bypasses "stale indexing". It also says to include the whole base in the prompt if it is under 200,000 tokens. The chapter could tell RAG as one of three ways to fetch context (in the prompt, by search tool, by index), not as the default.
2. Plain RAG is a 2020 design, and the creators of the later work say fixed retrieval is the weak point. Self-RAG (2023) says retrieving a fixed number of passages "regardless of whether retrieval is necessary" hurts. The story can be "retrieval moved from a fixed pipeline step to a tool the model calls".
3. The retrieved text is a security input. PoisonedRAG reports 90% attack success with five texts among millions. The chapter can treat the document store as untrusted input, with limits on who can write to it.
