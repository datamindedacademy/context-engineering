~2 min. The second component is the embedding model: the model that turns each chunk, and later each question, into a vector. You choose it, and embedding models differ in four ways that matter for that choice.

Languages. Some models know only English, others more than 100 languages. The model must know the language of your documents and of your users. A measurement on the 44 policy pages of the exercise: for the question "can I return a sweater that is too small", asked in Dutch, the exercise's small English model puts the returns rule 22nd of 44. A small multilingual model puts it 3rd. [speaker: the language of your customers' tickets]

[click] Domain. Most models are trained on general text. Some are made for one field: code, law, finance. In a field, words have their own meaning, and a model trained on that field knows them. The next slide shows what that changes.

[click] Vector size. From 384 numbers per text, as in the exercise, to about 3,000. More numbers can express finer differences between texts. On the same policy pages, the English question puts the returns rule 8th with the small model of 384 numbers, and 2nd with a larger model of the same family, with 768 numbers. A larger vector also takes more storage and makes the search slower.

[click] Input length. How much text the model reads for one vector, from 512 tokens to 32,000. A longer limit lets you embed a longer chunk as a whole. The model ignores what comes after its limit: with the exercise's model, a chunk longer than 512 tokens is cut off, and the end of the chunk is not in its vector.

(Measured 30 November 2026 on the 44 policy pages of `exercises/data/policies/`, chunked by heading as in the exercise (46 chunks), with fastembed; the rank is the rank of the page. "can I return a sweater that is too small": BAAI/bge-small-en-v1.5 (384 numbers, the exercise model): 1 `returns-2024` (the archived page), 2 `size-guide`, 8 `returns`. BAAI/bge-base-en-v1.5 (768 numbers): 1 `returns-2024`, 2 `returns`, 7 `size-guide`. "kan ik een trui terugsturen die te klein is": bge-small-en-v1.5: `returns` 22nd; sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (384 numbers): 1 `returns-2024`, 3 `returns`.)

(The ranges, read on the providers' pages on 30 November 2026. 384 numbers and 512 tokens: BAAI/bge-small-en-v1.5, https://huggingface.co/BAAI/bge-small-en-v1.5. 3,072 numbers: OpenAI text-embedding-3-large and Google gemini-embedding-2, https://developers.openai.com/api/docs/guides/embeddings and https://aistudio.google.com/docs/embeddings. 32,000 tokens and the models for code, law and finance: Voyage AI, https://docs.voyageai.com/docs/embeddings. More than 100 languages: BAAI/bge-m3, https://huggingface.co/BAAI/bge-m3.) [verify: the ranges come from a research pass that read summaries of the pages; read them on the pages before the course]

Bridge: all four come down to one thing: the model decides which texts are close.
