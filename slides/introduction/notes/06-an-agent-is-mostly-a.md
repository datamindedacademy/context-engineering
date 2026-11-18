One production agent's team counted how much.

[click] A typical task takes about fifty tool calls, so about fifty rounds of the loop.

[click] For every token the agent writes, it reads about a hundred. That follows from the pile: at every turn the model rereads everything, so fifty rounds of the loop means reading the pile fifty times. These are one product's averages. Source: https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus. An independent measurement of a coding agent on public benchmarks found the same shape: twelve to sixty-two turns per task, and from about fifty to more than five hundred tokens read for each token written. Source: https://arxiv.org/abs/2605.26297.

[click] So an agent spends most of its work reading. A page you put in early is reread on every round of the loop, about fifty times. What you put in the window decides most of what the agent reads.
