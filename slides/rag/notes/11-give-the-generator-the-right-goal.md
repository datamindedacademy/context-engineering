Knob four works on what the generator receives, and on what it is told to do with it.

[click] The instructions give the generator its goal for this step: answer from the passages; if they don't hold the answer, say so; name the source of each claim. Without the second line, the model fills the gaps from training, and the general guess comes back. With the third, the traveller can check the answer, and you can see which search went wrong. The planning skill gives the trip planner its procedure; these lines give the generator its goal when it answers from documents. They work like a note on the desk: answer only from these cards, and say which card each fact comes from.

[click] The window fills from the bottom: the instructions, then the passages, each with its source tag, and the question last, on top. The model reads the middle of a long window worst. One model provider advises putting long documents early in the prompt, before the question (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).

[click] Many travel documents are scans. A passport is a scanned page, and a table read as loose text loses its rows. A model that reads images can take the page as it is, with the date of expiry where the passport prints it. The search gains too. One published test embedded whole pages as images and found the right page more often than the best text pipeline (https://arxiv.org/abs/2407.01449). A photocopy keeps the table, and retyping it loses the columns.

[click] Fine-tuning trains the model on your own domain. It is rarely the first knob to turn. One knob is left, on the answer itself, after the generator writes it.
