The model provider measured, on its own sets of documents and questions, how often the right passage was missing from the top 20 results. Follow one path through the chart; the two faded bars after the first one belong to another path. On the chart, contextual embedding is context per chunk, and BM25 is keyword search. With embeddings alone, the right passage was missing for 5.7 questions in a hundred.

[click] With context per chunk, from knob one: 3.7.

[click] With keyword search added, from knob two: 2.9.

[click] With reranking, from knob three: 1.9. That is about two thirds fewer failed retrievals than embeddings alone. Each step is measured on top of the steps before it, so no single technique earned the whole gain. These are the provider's own sets, and your documents and questions will give their own numbers. Source: https://www.anthropic.com/news/contextual-retrieval With the right passages in the window, the second challenge starts: the generator has to use them well.
