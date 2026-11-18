A 2026 benchmark for agents keeps the tasks exactly the same and grows only the background: the description of the systems the agent works in, which it has to read. Each line is one model. On the left there is little to read, on the right a lot, and every line falls. Source: https://arxiv.org/abs/2602.07962.

[click] Follow the violet line. With about eight thousand tokens to read, a strong model at the time of the study solves seventy-two percent of the tasks.

[click] With two hundred fifty-six thousand tokens, the same model on the same tasks solves twenty-one percent. In the authors' words, performance drops sharply even though the underlying task does not change.

[click] The input still fit in the model's window, and the answers got worse anyway. A 2025 study of eighteen models gave this a name: context rot. Every model got worse as its input grew, even on simple tasks. Source: https://www.trychroma.com/research/context-rot.

[click] A bigger window doesn't remove the problem. One model provider reports this for its own 2026 model, on a test of finding things hidden in a long input: about eighty-five out of a hundred at up to a hundred twenty-eight thousand tokens, about twenty-six at a million. Source: https://deepmind.google/models/model-cards/gemini-3-1-pro/. A bigger desk lets you pile higher, and the pile is no easier to read. A fuller desk is also slower and costs more, because all of it is read again at every turn. The reason more to read gives worse answers lies in how the model reads its input.
