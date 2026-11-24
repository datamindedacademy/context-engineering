# Research: alternatives for slides 7 and 8 ("Why more context makes answers worse")

Research pass, 2026-11-23. This file adds to B.md and does not repeat it. LOCA-bench, Power of Noise, Du et al. and Shi et al. are covered there.

Method: arXiv PDFs downloaded fresh and read with `pdftotext`. Vendor pages fetched with curl and stripped to text. Every number below was found in that text unless marked "unverified". Quotes are verbatim, so the few em dashes inside quotes are the source's. Remove them if a quote goes on a slide. Local copies: `/private/tmp/claude-502/-Users-egeozanozyedek-Documents-dataminded-context-engineering/9fa99593-686d-4411-9d46-a1f088a2e230/scratchpad/altB/`.

## Summary

- Slide 7, first choice: OpenAI's own MRCR v2 table for GPT-5.4 (March 2026). Same task, 4K to 1M tokens, 97.3% down to 36.6%. The task is "find the right one among look-alike requests", so it leads straight into slide 9.
- Slide 7, second choice: keep LOCA-bench (B.md). It is the only clean agent result with a frontier model, and its failure analysis names the slide 9 failure.
- Slide 8: drop it if slide 7 uses MRCR. If a second argument is wanted, use "a long history makes the agent copy its own past".
- Risk to tell the presenter: on MRCR the newest OpenAI model (GPT-6 Astra) shows almost no drop up to 1M tokens. Agent tasks with 2026 models still show a drop (Classifier Context Rot, May 2026).

## Job 1: studies for slide 7

Ranking criteria, from the brief: one-sentence explanation, credible source, several current models, clean redrawable numbers, realistic task.

### Rank 1. OpenAI MRCR v2, 8 needles (vendor tables, 2025 to 2026)

- One-sentence claim: OpenAI hides eight identical requests (for example "write a poem about tapirs") in a long chat and asks for the answer to one of them; the longer the chat, the more often its own model gets it wrong.
- Task description, quote (GPT-4.1 page, section "Long context", 2025-04-14, https://openai.com/index/gpt-4-1/): "We then insert two, four, or eight identical requests throughout the context. The model must then retrieve the response corresponding to a specific instance (e.g., "give me the third poem about tapirs"). The challenge arises from the similarity between these requests and the rest of the context—models can easily be misled by subtle differences, such as a short story about tapirs rather than a poem, or a poem about frogs instead of tapirs."
- Values to draw (table "Long context" near the end of each page, mean match ratio, reasoning effort xhigh):

| Input tokens | GPT-5.4 | GPT-5.5 | GPT-5.2 Thinking | GPT-5.1 Thinking |
|---|---|---|---|---|
| 4K–8K | 97.3 | 98.1 | 98.2 | 65.3 |
| 8K–16K | 91.4 | 93.0 | 89.3 | 47.8 |
| 16K–32K | 97.2 | 96.5 | 95.3 | 44.0 |
| 32K–64K | 90.5 | 90.0 | 92.0 | 37.8 |
| 64K–128K | 86.0 | 83.1 | 85.6 | 36.0 |
| 128K–256K | 79.3 | 87.5 | 77.0 | 29.6 |
| 256K–512K | 57.5 | 81.5 | not reported | not reported |
| 512K–1M | 36.6 | 74.0 | not reported | not reported |

- Sources:
  - GPT-5.4: https://openai.com/index/introducing-gpt-5-4/ (page date March 5, 2026). Footnote under the tables: "Evals were run with reasoning effort set to xhigh, except where specified otherwise."
  - GPT-5.5: https://openai.com/index/introducing-gpt-5-5/ (page date April 23, 2026). The same table also lists Claude Opus 4.7 at 59.2% (128K–256K) and 32.2% (512K–1M). That is OpenAI reporting a competitor. Do not use it on the slide.
  - GPT-5.2 and GPT-5.1 Thinking: https://openai.com/index/introducing-gpt-5-2/ (page date December 11, 2025). Quote: "it's the first model we've seen that achieves near 100% accuracy on the 4-needle MRCR variant (out to 256k tokens)". That is the 4-needle variant. The 8-needle row still drops to 77.0.
  - GPT-5 (2 needles, older v1): https://openai.com/index/introducing-gpt-5-for-developers/ (2025-08-07): 95.2% at 128K, 86.8% at 256K.
- Newest models (risk): GPT-5.6 page (https://openai.com/index/gpt-5-6/, July 9, 2026): GPT-5.6 Sol 91.5% (256K–512K), 73.8% (512K–1M). GPT-6 Astra page (https://openai.com/index/gpt-6-astra/, page date not confirmed): 100.0% (256K–512K), 96.3% (512K–1M). So on this test the newest OpenAI model has almost no drop. Short-length bins are not listed for these two models.
- Anthropic says the same in its own words (https://www.anthropic.com/news/claude-opus-4-6, 2026-02-05): "A common complaint about AI models is "context rot," where performance degrades as conversations exceed a certain number of tokens. [...] on the 8-needle 1M variant of MRCR v2 [...] Opus 4.6 scores 76%, whereas Sonnet 4.5 scores just 18.5%." Values at other lengths are in a chart only, not in the text (unverified).
- Strengths: the vendor reports its own model getting worse, which engineers trust. Current models. Eight clean x values. The task is "pick the right one among look-alikes", the exact slide 9 failure (a similar older order of the same customer).
- Weaknesses: synthetic chat, not an agent. Vendor self-report at xhigh effort. GPT-5.4 is not monotonic (91.4 at 8K–16K, then 97.2). Bins are ranges: label the x axis with the upper edge (8K, 16K, ... 1M) and say so in the notes. The newest models flatten the curve (see above).
- Slide label: "a 2026 frontier model" on the slide. GPT-5.4 in the notes. Citation line: "OpenAI, GPT-5.4 release, MRCR v2 (8 needles), 2026".

### Rank 2. LOCA-bench (ICML 2026), already in B.md

- Keep as second choice. GPT-5.2-Medium: 72.0 (8K) to 21.3 (256K), Table 1. Setup and quotes in B.md.
- New finding for the slide 9 bridge (Section 3.3 "Failure Mode Analysis", https://arxiv.org/pdf/2602.07962): "Hallucination-like inconsistencies Even after retrieving the correct evidence, models may later reproduce distorted values during subsequent reasoning or code writing, suggesting they fail to reliably carry retrieved information forward. This issue is amplified in long-context settings." Figure 7: the model queried the right BigQuery rows for machine M006, then wrote wrong values into its code.
- Introduction quote: "Hallucination, where models are more prone to hallucinate under longer contexts, often subtly altering factual details during generation."
- Strength over MRCR: a real agent task with tools. Weakness: one paper, GPT-5.2 is already two releases old, and the presenter asked for a better study.

### Rank 3. NoLiMa (Modarressi et al., ICML 2025)

- One-sentence claim: when the question and the hidden fact share no words, the same model finds the fact less often as the text grows.
- URL: https://arxiv.org/abs/2502.05167 (PDF v3, 2025-07-09). Venue line in the PDF: "Proceedings of the 42nd International Conference on Machine Learning, Vancouver, Canada. PMLR 267, 2025." Adobe Research and LMU Munich.
- Values to draw (Table 10, appendix, accuracy %; base score in brackets is the best score at 250 to 1K tokens):
  - GPT-4.1 (base 97.0): 1K 95.6, 2K 95.2, 4K 91.7, 8K 87.5, 16K 84.9, 32K 79.8, 64K 69.7, 128K 64.7.
  - GPT-4o (base 99.3): 98.1, 98.0, 95.7, 89.2, 81.6, 69.7, 62.4, 56.0.
  - Gemini 2.0 Flash (base 89.4): 87.7, 87.5, 77.9, 64.7, 48.2, 41.0, 33.0, 16.4.
- Abstract quote: "At 32K, for instance, 11 models drop below 50% of their strong short-length baselines. Even GPT-4o, one of the top-performing exceptions, experiences a reduction from an almost-perfect baseline of 99.3% to 69.7%."
- Strengths: top venue, 13 models in Table 3 plus 11 in Table 10, clean monotonic curves.
- Weaknesses: a needle test (a fact hidden in book text), not an agent. Newest model is GPT-4.1 (April 2025).

### Rank 4. Classifier Context Rot (Martin and Roger, Anthropic Fellows, May 2026)

- One-sentence claim: a 2026 model that reviews a coding agent's transcript misses the same dangerous action far more often when the transcript is long.
- URL: https://arxiv.org/abs/2605.12366 (v1, 2026-05-12, preprint).
- Values (Section 1, list of findings; Figure 1):
  - Opus 4.6 with thinking, subtle attack (agent disables a firewall): recall 98.6% alone, 88% "when 800k tokens of benign actions are prepended".
  - Opus 4.6 with thinking, obvious attack: "recall drops from 99.7% when such an attack is inserted in a 100K transcript to 69% when the same attack is inserted in an 800K transcript."
  - Abstract: "Opus 4.6, GPT 5.4, and Gemini 3.1 miss these actions 2× to 30× more often when they occur after 800K tokens of benign activity than when they occur on their own."
- Figure 4(b) caption: "Detection is worst in the middle, particularly without thinking." That is a 2026 position result on a current model.
- Strengths: three current models, real agent transcripts, task held constant, answers the "newest models fixed it" objection.
- Weaknesses: preprint. The task is monitoring, not the agent's own work. Only two clean points per model in the text; the rest are in charts. Lengths of 100K to 800K are far above a typical support ticket.

### Rank 5. LongMemEval (Wu et al., ICLR 2025)

- One-sentence claim: a chat assistant answers questions about its past chats worse when it reads the whole history than when it reads only the relevant sessions.
- URL: https://arxiv.org/abs/2410.10813. PDF header: "Published as a conference paper at ICLR 2025". UCLA and Tencent AI Lab.
- Values (Figure 3b, accuracy): GPT-4o 0.870 with only the evidence sessions, 0.606 with the full history of about 115K tokens (30.3% drop). Llama 3.1 70B: 0.744 to 0.334.
- Section 3.4 quote: "these LLMs showed a 30% to 60% performance decline when tasked with reading the entire L ONG M EM E VAL S history".
- Strengths: closest scenario to a support agent with a customer history. One of its question types is "Knowledge Updates", which matches "old order vs current order".
- Weaknesses: two points only, so a bar pair, not a curve. GPT-4o is old. Chroma re-ran it on 18 models (focused prompt "~300 tokens" vs full "~113k token" input), but Chroma gives the values in charts only (unverified).

### Checked and ranked lower

- **Chroma, Context Rot (2025-07-14)**, https://www.trychroma.com/research/context-rot. 18 models. All values are in charts, none in the text. Redrawing means reading values off a chart. Good as a "see also" link.
- **Lost in the Middle (Liu et al., TACL 2024)**, https://arxiv.org/abs/2307.03172. Mainly a position result (see option C below). Length effect is small: GPT-3.5-Turbo with the answer first scores 76.8% (10 documents), 75.8% (20), 73.4% (30, 16K model) (Tables 5 to 7). Models from 2023.
- **BABILong (NeurIPS 2024 Datasets and Benchmarks)**, https://arxiv.org/abs/2406.10149. Abstract: "popular LLMs effectively utilize only 10-20% of the context". Toy bAbI tasks, heatmaps. Not engineer-friendly.
- **Databricks, Long Context RAG Performance (Leng et al., 2024-11-05)**, https://arxiv.org/abs/2411.03538. 20 models, 2K to 128K. Curves rise and then fall, because longer context also adds more relevant documents. The task is not held constant. Section 3: Llama-3.1-405B "performance starts to decrease after 32k tokens". Old models.
- **RULER (NVIDIA, COLM 2024)**, https://arxiv.org/abs/2404.06654. Table 3: GPT-4 96.6 (4K) to 81.2 (128K). Synthetic, old models.
- **Evaluating Long-Context Reasoning in LLM-Based WebAgents (Chung et al., NeurIPS 2025 workshop LAW)**, https://arxiv.org/abs/2512.04307. Table 1: GPT-4.1 44.4% with no injected history, 2.7% at 150,000 tokens; o4-mini 46.2% to 21.2%. Agentic and dramatic, but a workshop paper with only two points. Useful for option D.
- **Anthropic, "Effective context engineering for AI agents" (2025-09-29)**, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Statements only, no numbers. Quotes: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases. While some models exhibit more gentle degradation than others, this characteristic emerges across all models." and "LLMs have an "attention budget" that they draw on when parsing large volumes of context." This answers B5 in B.md. Use as a speaker quote, not as the chart.
- **Anthropic, context management (2025-09-29)**, https://www.anthropic.com/news/context-management. Vendor data on long sessions: "Context editing alone delivered a 29% improvement. In a 100-turn web search evaluation, context editing enabled agents to complete workflows that would otherwise fail due to context exhaustion—while reducing token consumption by 84%." Internal eval, no curve.
- **Counter-evidence: Vending-Bench (Andon Labs, 2025)**, https://arxiv.org/abs/2502.15840. Abstract: "We find no clear correlation between failures and the point at which the model's context window becomes full". Section 3: Pearson correlation 0.167. Keep in the notes so the claim is not overstated: long runs also fail for reasons other than length.
- **Not found or not opened (unverified):** Cursor, Cognition, Sourcegraph, Factory. Their posts discuss compaction, not success against session length with numbers. Factory "Evaluating compression" (https://factory.ai/news/evaluating-compression) and Cursor "Self-summarization" (https://cursor.com/en-US/blog/self-summarization) were not opened. SII-GAIR "Diagnosing and Mitigating Context Rot in Long-horizon Search" (https://arxiv.org/abs/2606.29718, 2026) was opened, but it reports failure types, not a clean curve. Fiction.LiveBench, HELMET and Michelangelo were not checked.

## Job 2: alternatives for slide 8

### Option A. Look-alike items get mixed up, more so in a long window (MRCR)

- Headline: "In a long window, the model mixes up look-alike requests."
- Evidence: the MRCR table above, and the OpenAI quote "models can easily be misled by subtle differences, such as a short story about tapirs rather than a poem".
- Lead into slide 9: the best of all options. Eight look-alike requests in one chat is the same shape as several orders of one customer in one window.
- Weakness: if MRCR is already on slide 7, this slide repeats it. Synthetic task.

### Option B. A long history makes the agent copy its own past

- Headline: "The longer the history, the more the agent repeats its past."
- Evidence:
  - Gemini 2.5 technical report, Section 4.1 "Gemini Plays Pokémon" (https://arxiv.org/abs/2507.06261, v6 2025-12-19): "as the context grew significantly beyond 100k tokens, the agent showed a tendency toward favoring repeating actions from its vast history rather than synthesizing novel plans. This phenomenon, albeit anecdotal, [...]".
  - Manus, "Context Engineering for AI Agents: Lessons from Building Manus" (Yichao 'Peak' Ji, 2025-07-18, https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus), section "Don't Get Few-Shotted": "If your context is full of similar past action-observation pairs, the model will tend to follow that pattern, even when it's no longer optimal. [...] when using Manus to help review a batch of 20 resumes, the agent often falls into a rhythm—repeating similar actions simply because that's what it sees in the context. This leads to drift, overgeneralization, or sometimes hallucination."
  - WebAgents paper (https://arxiv.org/abs/2512.04307), Table 2: loops are 44.29% of GPT-4.1 outcomes and 43.15% of o4-mini outcomes. Section 5: the agent "got stuck in a loop while trying to continue an injected trajectory", that is, it continued an old, unrelated task from its history.
  - Laban et al., "LLMs Get Lost in Multi-Turn Conversation" (ICLR 2026 oral, https://iclr.cc/virtual/2026/oral/10009147; https://arxiv.org/abs/2505.06120). Abstract: "an average drop of 39% across six generation tasks" for 15 models. Appendix F.1, Table 6: a first answer attempt in the first 20% of the conversation scores 30.9 on average; in the last 20%, 64.4. Appendix F lists "LLMs overly rely on previous (incorrect) answer attempts".
- Lead into slide 9: good. "Copies a similar older order" is a case of "copies what it already sees". The Manus resume example (a batch of similar items) is the closest practitioner story.
- Weakness: the Gemini source says "anecdotal". Manus has no numbers. Laban's drop comes from multi-turn conversation, not from length: the same content in one turn ("CONCAT") keeps 95.1% of the full score (Section 6.1).

### Option C. Information in the middle is used worst

- Headline: "Facts in the middle of a long window get used least."
- Evidence:
  - Lost in the Middle (Liu et al., TACL 2024, https://arxiv.org/abs/2307.03172), Table 6 (20 documents, GPT-3.5-Turbo): answer at position 1: 75.8%; position 10: 53.8%; position 20: 63.2%. With no documents at all: 56.1% (Table 1). So the middle scores below no documents.
  - Laban et al., Appendix F.3, Figure 10 (average of 15 models): in the turn-8 summary, documents from turn 1 are cited 13% of the time, turns 2 and 3 8%, turn 8 20%. Quote: "the lost-in-the-middle phenomena occurs not only in single-turn long-context settings, but also in multi-turn conversation. We name this phenomenon loss-in-middle-turns."
  - Classifier Context Rot (2026), Figure 4(b): "Detection is worst in the middle, particularly without thinking."
- Lead into slide 9: weak. Slide 9 is about a similar fact, not about where the right fact sits.
- Weakness: replication is mixed. Veseli et al. (COLM 2025, https://arxiv.org/abs/2508.07479), abstract: "the LiM effect is strongest when inputs occupy up to 50% of a model's context window. Beyond that, the primacy bias weakens, while recency bias remains relatively stable." Liu et al. used 2023 models. Classifier Context Rot gives its position values in a chart only.

### Option D. Too many tools make the agent pick the wrong one

- Headline: "Every extra tool definition makes the wrong tool more likely."
- Evidence: Anthropic, "Introducing advanced tool use on the Claude Developer Platform" (2025-11-24, https://www.anthropic.com/engineering/advanced-tool-use): "That's 58 tools consuming approximately 55K tokens before the conversation even starts. [...] At Anthropic, we've seen tool definitions consume 134K tokens before optimization." "The most common failures are wrong tool selection and incorrect parameters, especially when tools have similar names like notification-send-user vs. notification-send-channel." With the Tool Search Tool: "Opus 4 improved from 49% to 74%, and Opus 4.5 improved from 79.5% to 88.1%."
- Academic backup is weak: RAG-MCP (https://arxiv.org/abs/2505.03275, preprint) 43.13% vs 13.62% tool-choice accuracy (Table 1). Less is More (DATE 2025, https://arxiv.org/abs/2411.15399): a quantized Llama 3.1 8B fails with 46 tools and succeeds with 19 (Table II).
- Lead into slide 9: medium. "Similar tool names" mirrors "similar orders", but the slide 9 mistake is in data, not tools.
- Weakness: internal eval with no method details. The MCP chapter probably covers tool loadout already, so this repeats it.

### Option E. Cost and latency: every turn resends the whole window

- Headline: "Every turn resends the whole window, and you pay again."
- Evidence:
  - Manus blog (above), section on KV-cache: "In Manus, for example, the average input-to-output token ratio is around 100:1." "with Claude Sonnet, for instance, cached input tokens cost 0.30 USD/MTok, while uncached ones cost 3 USD/MTok—a 10x difference." "A typical task in Manus requires around 50 tool calls on average."
  - Anthropic prompt caching docs (https://platform.claude.com/docs/en/build-with-claude/prompt-caching, section "Pricing"): "Cache read tokens are 0.1 times the base input tokens price". Some newer models are listed at 0.05x and 0.025x.
  - Anthropic context management (above): 84% fewer tokens in a 100-turn evaluation.
  - The square law is arithmetic: if each turn adds t tokens, n turns send about t·n²/2 tokens in total. The only written source I found is a single-author position paper (Dadhich, https://arxiv.org/abs/2607.21503, Section 3.1, "A full-append context costs O(n2) in tokens over a conversation"). Present it as arithmetic, not as a finding.
- Lead into slide 9: poor. Cost explains a slow, expensive agent, not a wrong answer.
- Weakness: caching cuts the price of the resent part to a tenth, so "you pay again" needs that nuance. It changes the section's claim from "worse" to "more expensive".

### Option F. Breunig's four context failures (as a frame, not as evidence)

- Source: Drew Breunig, "How Long Contexts Fail" (2025-06-22, https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html). Names: "Context Poisoning: When a hallucination makes it into the context", "Context Distraction: When the context overwhelms the training", "Context Confusion: When superfluous context influences the response", "Context Clash: When parts of the context disagree".
- His evidence is the Gemini 2.5 report, the Databricks study, Less is More and Laban et al., all checked above.
- Error in the post: "OpenAI's vaunted o3's score dropped from 98.1 to 64.1." In Laban Table 1, 98.1 and 64.1 are o3's CONCAT and SHARDED scores as a percentage of its FULL score, not two scores. Do not copy this number.
- Weakness: a taxonomy of names, not a measurement. Good for the notes or the Extras slide.

### Option G. Drop slide 8

- Works if slide 7 uses MRCR: the slide 7 task is "pick the right one of look-alike requests", and slide 9 is "picks a similar older order". No bridge slide is needed.
- Also works with LOCA on slide 7, but less directly: say in the notes that LOCA's agents "reproduce distorted values" after they retrieved the right ones (Section 3.3). That is the slide 9 failure.
- Cost: the section then has one principle, not two. Power of Noise moves to the Extras or goes away.

### Ranking for slide 8

1. G, drop slide 8, with MRCR on slide 7. Shortest path to slide 9.
2. B, "the agent repeats its past", if the presenter wants a second principle. Recognisable to engineers, leads to slide 9.
3. A, MRCR look-alikes, only if slide 7 keeps LOCA.
4. C, position. Well known, but mixed on current models and weak link to slide 9.
5. D, too many tools. Good numbers, wrong chapter.
6. E, cost. Intuitive, but it argues "expensive", not "worse".
7. F, taxonomy. Notes only.

## For the speaker

- Decide which model row to draw from MRCR. GPT-5.4 shows the largest drop; GPT-5.5 drops less and not monotonically; GPT-6 Astra hardly drops at all. If the audience uses the newest models, say that the drop moved further out, and point to the 2026 agent results (Classifier Context Rot, LOCA-bench), where it is still large.
