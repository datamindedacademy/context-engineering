~2.5 min. The same model does the same task worse when it has more to read. This is a benchmark from a research paper. It gives an agent the same tasks with tools, and changes only one thing: how much data sits behind the tools, and so how much text the tool results put in the window. That amount is on the x axis, from 8,000 to 256,000 tokens. The y axis is the share of tasks the agent gets right. Each line is one model, from seven providers.

Every line falls. The best model here does 96 of 100 tasks at the shortest length and about 15 at the longest. The tasks and the models stay the same; only the amount to read grows. (LOCA-bench, ICML 2026, figure 1; one of the models goes from 72% of the tasks at 8,000 tokens to 21% at 256,000. https://arxiv.org/abs/2602.07962 [verify: the authors of the paper, for the source line, and the two values read from the figure])

Why does this happen? The cause is attention. For every token it writes, the model spreads its attention over everything in the window. The more there is in the window, the smaller the share of attention that the piece that matters gets, and the more look-alikes compete with it. It is not chance, and it is not the randomness of the model: the drop is there when the model always picks its most likely word, and researchers measured it before models could reason step by step. A model provider's guide says it this way: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [verify: a primary source for the drop at temperature 0]

Each piece you add may help one step, and it is one more thing that takes attention away at every later step.

The consultant again: a folder with eight letters that look almost the same. The thicker the folder, the more often the consultant quotes the wrong letter.

A larger window is not the fix. The window has room for it; the model reads it worse. That is the second reason to treat the window like gold.

Bridge: now one agent where this happens: the agent of this course.
