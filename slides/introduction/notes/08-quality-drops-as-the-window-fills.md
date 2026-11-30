~2.5 min. It is not one unlucky ticket: the same model does the same task worse when it has more to read. Here is a test that a model provider runs on its own models. It hides eight look-alike requests in one long chat, for example eight times "write a poem about tapirs", and then asks for the answer to one of them: "give me the third poem about tapirs". The model and the task stay the same. Only the length of the chat changes, from a few thousand tokens to a million. The whole chat sits in the window, so the axis says tokens in the window. In the provider's words: "The challenge arises from the similarity between these requests and the rest of the context." https://openai.com/index/gpt-4-1/

[click] With a short chat, 4,000 to 8,000 tokens, the provider's model of March 2026 scores 97 out of 100. Each point is a range of lengths; the label under it is the top of the range. The score says how closely its answer matches the right one.

[click] Then the chat grows. Up to 256,000 tokens it is still 79. Up to a million, 37. Same model, same task, only more to read. The line is not smooth at the start, the trend is. The values are from the provider's release page for GPT-5.4, MRCR v2 with 8 needles, at its highest reasoning setting: 97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6. https://openai.com/index/introducing-gpt-5-4/

Look at what goes wrong: the misses are mix-ups between look-alikes. The provider again: models "can easily be misled by subtle differences, such as a short story about tapirs rather than a poem". https://openai.com/index/gpt-4-1/ An agent's window holds look-alikes too: similar records from a tool, similar results from earlier steps. The support agent's 2022 order was one. Each piece you add may help one step, and it is one more thing to mix up at every later step.

The consultant again: a folder with eight letters that look almost the same. The thicker the folder, the more often the consultant quotes the wrong letter.

Two more facts. The newest model of the same provider scores 96 to 100 on this test at the two longest lengths: on this test the drop moved further out. https://openai.com/index/gpt-6-astra/ On agent tasks the drop is still there. LOCA-bench gave an agent the same tool-using tasks and changed only how much data sat behind its tools: 72% of the tasks done at 8,000 tokens, 21% at 256,000 (ICML 2026). https://arxiv.org/abs/2602.07962 A model provider's guide says the same for every model: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

A larger window is not the fix. The support agent's window was large enough for all 90 orders, and the reply was still wrong. The window has room for it; the model reads it worse.

Bridge: so more is not better. What belongs in the window, and how do you keep the rest out? That is context engineering.
