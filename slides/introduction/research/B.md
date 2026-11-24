# Research: section B "Why more context makes answers worse" (slides 7 to 9)

Verifier pass, 2026-11-23. Every quote below was found in the source text: arXiv PDFs downloaded fresh and read with `pdftotext`, the Chroma page fetched and stripped to text. Verifier copies: `/private/tmp/claude-502/-Users-egeozanozyedek-Documents-dataminded-context-engineering/9fa99593-686d-4411-9d46-a1f088a2e230/scratchpad/verB/` (pon, pwl, loca, du, shi .pdf/.txt, chroma.txt).

## 1. Confirmed

### B1, slide 8 "Almost right is the worst noise": the claim holds

Verdict: keep it on slide 8. It does not need to move into the notes of "The reply comes last".

Headline wording that matches the sources (generic, not about orders): "A passage that looks related but does not hold the answer misleads the model more than unrelated text." The current headline ("A similar but wrong fact misleads the model more than unrelated text") is also covered, if Chroma is cited next to Power of Noise (see the scope note under 2).

**Main source: Cuconasu et al., The Power of Noise, SIGIR 2024**
- URL: https://arxiv.org/abs/2401.14887 (DOI 10.1145/3626772.3657834). Publisher: Sapienza University of Rome and Technology Innovation Institute, SIGIR 2024 (July 14 to 18, 2024). arXiv v1 2024-01-26, v4 2024-05-01.
- Setup for the notes, before any number: the researchers asked questions from a public question set (NQ-open). The model got the one Wikipedia passage that holds the answer, plus other 100-word Wikipedia passages. In one run the added passages were the search engine's top hits that do not hold the answer (they look related). In the other run they were random passages. Same passage size, same count, same position.
- Values (Tables 1 and 2, accuracy, gold passage next to the question, 4 added passages):
  - Llama2-7B: answer passage only 0.56; plus 4 random passages 0.52; plus 4 related passages 0.38.
  - Phi-2: 0.37 related vs 0.43 random. Falcon-7B: 0.27 vs 0.39. MPT-7B: 0.21 vs 0.29.
  - Exact table values (Llama2, Near, 4): 0.5642 baseline, 0.5221 random, 0.3795 related.
- Related passages scored lower than random passages in every matched cell of Tables 1 and 2: 71 of 71 cells (4 models, 3 positions, 1 to 18 passages). I recounted this by script from the PDF text.
- Quotes:
  - "Distracting documents, while not directly answering the query, are semantically or contextually linked to the topic. For instance, if one asks for the color of Napoléon's horse, a passage describing the color of Joséphine de Beauharnais' (Napoléon's first wife) horse, while not containing the right information, would be highly related. Random documents have no relation whatsoever to the query"
  - "we add to the gold document a set of distracting documents, i.e., documents with high retrieval scores but not containing the answer"
  - "each Wikipedia article in this dump was segmented into non-overlapping passages of 100 words"
  - "adding just one distracting document causes a sharp reduction in accuracy, with peaks of 0.24 (−25%)"
  - "Notably, this performance degradation is much less accentuated when compared to the earlier setting with distracting documents." (said of random passages in the far and mid positions)
- Models: Llama2-7B, MPT-7B, Phi-2 (2.7B), Falcon-7B, all quantized to 4 bits, greedy decoding, answers of at most 15 tokens ("a maximum response length of 15 tokens").
- Citation line if the slide shows the values: "Cuconasu et al., The Power of Noise, 2024".

**Caveat for the notes: random passages sometimes helped (same paper)**
- Claim: in the same paper, random passages did not only hurt less. With the answer passage next to the question, they often raised accuracy above the answer-only score. So the slide must not say that unrelated text is harmless or that it always hurts. Say only that the related passage is worse.
- Quotes: "Against our expectations, the performance does not deteriorate in the presence of noise, as can be seen in Table 2. Instead, we observe an improvement in performance under the best-performing setting (near [I, , ⋆, Q]), with an improvement of 0.08 (+36%) in the case of MPT." Abstract: "adding random documents in the prompt improves the LLM accuracy by up to 35%."
- URL: https://arxiv.org/abs/2401.14887, SIGIR 2024.

**Reproduction: Mazuryk, Dolmans, Gehringer, The Powerless Noise, SIGIR 2026**
- URL: https://arxiv.org/abs/2607.03615 (DOI 10.1145/3805712.3808556). Publisher: University of Amsterdam, SIGIR 2026 reproducibility paper. arXiv v1 2026-07-03, v2 2026-07-10.
- Claim: a 2026 reproduction confirms that related passages lower accuracy, and random passages do not, when the answer passage sits next to the question. The gain from random passages is fragile: small changes to the prompt or the answer length limit make it appear, weaken or disappear. Three newer models (Mistral-7B, Falcon3-7B, Qwen2.5-7B) lose accuracy when random passages are added.
- Quotes: "Importantly, document positioning does not change the qualitative differences between document types: distracting documents consistently reduce accuracy, whereas random documents do not in the Near configuration." / "the Power-of-Noise pattern proves highly sensitive to inference configuration: it can appear, weaken, or disappear under small changes to prompt formulation and decoding limits." / "Mistral, Falcon3 and Qwen2.5 vary in accuracy, the Power-of-Noise effect is absent: accuracy is highest when only the gold document is provided and decreases as random documents are added."
- Note: Llama3 showed a rise, but the paper traces it to broken outputs (placeholder text in 73.6% of answers). Do not cite Llama3 as evidence either way.

**Current models: Chroma, Context Rot, 2025**
- URL: https://www.trychroma.com/research/context-rot (https://research.trychroma.com/context-rot redirects there; the card already uses the www URL). Publisher: Chroma technical report, Kelly Hong, Anton Troynikov, Jeff Huber. Date: 2025-07-14.
- Claim: with 18 current models (including GPT-4.1, Claude 4, Gemini 2.5, Qwen3), one look-alike wrong sentence added to a long text lowers accuracy against the same long text with only the answer sentence, and four look-alikes lower it more. The question asks for "the best writing advice I got from my college classmate". The look-alikes are hand-written: advice from a college professor, the worst advice, advice from a classmate in high school, advice the writer no longer believes. The values are in charts only.
- Quotes: "Distractors are topically related to the needle, but do not quite answer the question Irrelevant content is unrelated to the needle and question" / "Even a single distractor reduces performance relative to the baseline (needle only), and adding four distractors compounds this degradation further." / "the impact of distractors and their non-uniformity amplifies as input length grows across models"
- Model split, for the notes: "Claude models consistently exhibit the lowest hallucination rates. [...] GPT models show the highest rates of hallucination, often generating confident but incorrect responses when distractors are present." On the slide, use no vendor names: "some models answer wrongly, others say they cannot find it".
- How much it depends: "distractors do not have uniform impact. For example, in our arXiv haystack and PG essay needle combination, we can see that distractor 3 (red) causes greater performance decline relative to the other distractors." In a separate test (answer sentence that blends in with the text around it), the effect showed in one text set and "only minimal performance differences" in the other: "Testing across only two topics is insufficient to draw a generalizable conclusion that higher needle-haystack similarity degrades model performance on this task."
- No citation line from Chroma unless the slide shows one of its charts.

**Backup, maths: Shi et al., Large Language Models Can Be Easily Distracted by Irrelevant Context, ICML 2023**
- URL: https://arxiv.org/abs/2302.00093. Publisher: Google, ICML 2023 (PMLR 202). arXiv v1 submitted 2023-01-31.
- Claim: in school maths word problems with one irrelevant sentence added, a sentence on the same topic hurts more than one on another topic. code-davinci-002 with chain-of-thought prompting: 63.1% with an in-topic sentence, 80.7% with an off-topic one (micro accuracy, Table 4). The gap depends on the model and the prompt: text-davinci-003 with least-to-most prompting, 75.4% vs 76.9%. Across the Table 4 rows the gap runs from 1.5 to 19.4 points.
- Quote: "For both models, we find that (1) in-topic sentences with (2) role name overlap and (3) in-range numbers are generally more challenging"
- Weak support only: the in-topic sentence is a related fact, not a look-alike answer.

### B2, slide 7 "Quality drops as the window fills": figure chosen

**Pick: Zeng, Huang, He, LOCA-bench, ICML 2026, Table 1, the GPT-5.2-Medium row**
- URL: https://arxiv.org/abs/2602.07962 (PDF https://arxiv.org/pdf/2602.07962). Publisher: HKUST, arXiv v1 2026-02-08; ICML 2026 poster (https://icml.cc/virtual/2026/poster/64486, page title "ICML Poster LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth", ICML 2026).
- Values to redraw (tasks completed, %, 75 runs per length, x axis in thousands of tokens of data behind the tools): 8K 72.0, 16K 70.7, 32K 60.0, 64K 52.0, 96K 44.0, 128K 38.7, 256K 21.3.
- Quote: "Table 1. Detailed accuracy of model performance under different environment description lengths." Row: "GPT-5.2-Medium 72.0 70.7 60.0 52.0 44.0 38.7 21.3 51.2".
- Setup sentence for the notes, before any number: "The researchers gave an agent the same tool-using tasks, for example collecting final-exam dates from course pages and emails into a spreadsheet, and changed only how much data sat behind its tools, from about 8,000 to 256,000 tokens."
- Setup quotes: "we instead keep the task semantics fixed and systematically expand the environment state to isolate the effect of context length" / "We automatically vary the environment states for 7 different environment description length spanning 8K, 16K, 32K, 64K, 96K, 128K, or 256K tokens. For each length, we use five random seeds [...] leading to 75 samples at each length." / "tasks using the ReAct agent scaffold".
- What the x axis measures: "all tool outputs an agent would need to read, then tokenize this aggregated text [...] its token count under GPT-4's tokenizer is recorded as the Environment Description Length." Say "the data the agent has to read through", not "the window size".
- Unit: "Each run is scored as a binary outcome: 1 if the task is completed successfully and 0 otherwise. We evaluate each model on all tasks and report the mean accuracy." Axis label: "tasks completed (%)".
- Same task, worse result: "most models perform strongly when the context is short, with accuracy typically above 70%. As the context grows, performance drops sharply even though the underlying task does not change".
- Window sizes, from the paper: "Claude-4.5-Opus, GPT-5.2-Medium, and Gemini-3-Flash have maximum context lengths of 200K, 400K, and 1050K tokens respectively". So 256K is inside the 400K window of the chosen model. Claude-4.5-Opus (96.0 down to 14.7) has a 200K window, and the paper truncates inputs over the limit ("we truncate it by keeping the last tokens up to the model's maximum context length"), so its 256K point mixes two effects. That is a good reason not to pick it.
- Citation line: "Zeng et al., LOCA-bench, 2026".
- Slide labels: "one frontier model" on the slide, GPT-5.2-Medium in the notes only.
- Notes caveats: the 8K and 16K values are almost flat (72.0, 70.7); the drop starts after 16K. A longer environment means more records behind the same instruction (more courses, more emails), not the same input padded with filler.
- Card Sources: replace Chroma and Liu et al. with https://arxiv.org/abs/2602.07962. Liu et al. (Lost in the Middle) moves to the Extras slide "The middle is read worst".

**Backup (length alone, no agent): Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval, Findings of EMNLP 2025**
- URL: https://arxiv.org/abs/2510.05381 (ACL Anthology: https://aclanthology.org/2025.findings-emnlp.1264). Publisher: UIUC, Amazon and others. arXiv v1 2025-10-06.
- Claim: accuracy still drops when the filler is whitespace, or is masked so the model cannot attend to it, while the model retrieves the evidence perfectly. Table 3 (masked filler): Llama-3.1-8B-Instruct on GSM8K maths, 86.1% with no filler, 19.6 points lower with 30,000 masked tokens.
- Quote: "even when models can perfectly retrieve all relevant information, their performance still degrades substantially (13.9%–85%) as input length increases but remains well within the models' claimed lengths. This failure occurs even when the irrelevant tokens are replaced with minimally distracting whitespace, and, more surprisingly, when they are all masked".
- Citation line: "Du et al., Context Length Alone Hurts, 2025".
- Avoid its Table 2 (closed models): the row is labelled "Claude-3.5" while the text says "Claude-3.7-Sonnet", and its VarSum and HumanEval rows are identical (90.2, -0.6, -5.4, -4.8). I confirmed both defects in the PDF text.

## 2. Refuted or unconfirmed

- **B2, "no input was cut" for GPT-5.2-Medium (unconfirmed inference).** The paper gives the 400K window and the 256K environment length, so the data fits. The paper does not say that no GPT-5.2-Medium run was truncated: the window also holds the instructions, the agent's reasoning and repeated tool calls, and the length is counted with the GPT-4 tokenizer, not the model's own. Say in the notes "the data fits in the model's window", not "no input was cut".
- **B1, cell count (corrected).** The researcher wrote 65 matched cells. The tables have 71 matched cells (row 0 and "no-mid" and "-" cells left out). The direction is the same: related passages score lower in all 71.
- **B1, "an extraction prompt of 15 tokens at most" (corrected).** The paper limits the answer, not the prompt: "a maximum response length of 15 tokens", and the task asks for an answer of at most five tokens.
- **B1, Shi et al. gap range (corrected).** The researcher wrote 17.6 to 1.5 points. In Table 4 (micro accuracy, in-topic vs off-topic) the gaps run from 1.5 (text-davinci-003, least-to-most) to 19.4 (code-davinci-002, program prompting). 17.6 is only the chain-of-thought row.
- **B1, scope of "looks like the answer but is wrong".** Power of Noise defines its passages as related to the topic and not holding the answer ("not directly answering the query"). They are not always look-alike wrong answers. Chroma's distractors are look-alike wrong answers, but Chroma has no swap against unrelated text of the same length. Each source alone supports part of the headline; together they support it. On the slide, say "similar" or "looks related", not "a wrong answer that looks right", unless Chroma is the cited source.
- **B1, Amiraz, Cuconasu et al., The Distracting Effect, ACL 2025 (https://arxiv.org/abs/2505.06914).** Not opened by the researcher or by me. Do not cite.

## 3. For the speaker

- **B4 (slide 9, also slide 16 "Back to the ticket"):** Which ticket does the exercise use, and which order is it about? Which similar older order does the reply use by mistake? How large is the order history (orders, or tokens) when the reply is written? Both slides need the same values, so give them once from the exercise fixtures.

## 4. Screenshot candidates

None. No incident gap was researched in this run (B7 is over the cap). Slide 7 uses a redrawn chart, not a screenshot.

## Not researched in this run

- **B3 (slide 7):** confirm the chosen figure's input is well inside the model's window, from the model card or provider docs. Partly answered: the LOCA-bench paper itself states 400K for GPT-5.2-Medium (quoted above). The provider's own docs are not checked, and no model-card result at full window is found.
- **B5 (slide 7):** a primary source for "every piece competes for the same attention", for example the "attention budget" passage in Anthropic's "Effective context engineering for AI agents" (2025).
- **B6 (slides 7, 9):** a published result that ties the drop to a long multi-turn run, for example Laban et al. 2025, "LLMs Get Lost in Multi-Turn Conversation".
- **B7 (slide 9):** a published incident of a deployed support bot that answered from the wrong or stale record already in its context.
