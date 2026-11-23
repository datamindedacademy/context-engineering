~2 min. Start with the model alone: the component inside every agent. Text goes in, text comes out.

[click] What it knows comes from two places. The first is its training: what it learned once, from a large amount of text, up to a cutoff date. It knows how online stores work in general. It knows nothing about this store, this customer or this order.

[click] The second is its context window: the fixed-size input it reads at each step. It starts empty. Everything in it is what the harness puts there: the instructions, the ticket, later the tool results. What is in the window at one step is the context. The provider's docs separate the two in the same way: the context window is "all the text a language model can reference when generating a response", "different from the large corpus of data the language model was trained on". https://platform.claude.com/docs/en/build-with-claude/context-windows

If a fact is not in the training and not in the window, the model does not have it.

[click] And the only thing it does is write text. It can't look up an order, send a refund or open a file.

Everyday comparison, which comes back in this part: a consultant at a desk with one folder. In their head, what they learned over the years. On the desk, only the pages in the folder. They can't leave the desk; they can only write.

Bridge: so how does an agent ever act? Through tools.
