~2 min. Does it matter where in the window a fact sits? A research team tested it. They gave a model a question and 20 documents, one of which holds the answer, and moved that document from the first place to the last. Everything else stayed the same.

[click] At the start of the window: 76 out of 100 answers right. At the end: 63. The model uses the start and the end of its window best.

[click] In the middle: 54. The line sags in the middle. The paper calls it "a distinctive U-shaped performance curve": performance "is highest when relevant information occurs at the very beginning (primacy bias) or end of its input context (recency bias)". The values, for GPT-3.5-Turbo with 20 documents: 75.8, 57.2, 53.8, 55.4 and 63.2 for the answer at place 1, 5, 10, 15 and 20 (Table 6). https://arxiv.org/abs/2307.03172

[click] And the dashed line: the same model with no documents at all, from what it knows, scores 56 (Table 1). With the answer in the middle, it does worse than with nothing to read.

Think of the support agent's window: the instructions at the start, the reply written at the end, and the tool results in the middle. The order history sat in the middle. A long window has a long middle. The less you put in the window, the less there is to lose in the middle.

Two caveats. These are models from 2023, and a later study found the effect strongest when the input fills up to about half of the window: "Beyond that, the primacy bias weakens, while recency bias remains relatively stable." https://arxiv.org/abs/2508.07479 And it shows up in long conversations too: in one study, documents from the middle turns were cited least, which the authors call "loss-in-middle-turns". https://arxiv.org/abs/2505.06120

Bridge: stands on its own. In the flow it fits after the support agent's wrong reply ("With every order in the window, the agent picks the wrong one"), as one more reason the order history hurts.
