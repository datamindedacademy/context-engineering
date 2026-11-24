~2 min. Why does more in the window make answers worse? One reason is in how the model reads. To write each next token, the model weighs every token in its window: how much does this one matter now? That weighing is called attention, and the weights of one step add up to a fixed total. In a short window, the support agent's window holds the instructions, the tool list, the ticket and the order. The order the step needs gets a large share.

[click] Now a long window: the same pieces, and six more tool results around the order. The total attention is the same. It is spread over more pieces, so the order gets a smaller share. The bar draws the shares as equal to keep it simple; in a real model they are not equal, but they still add up to the same total. A trained model does put more weight on what matters. But every other piece still takes some share, and the more pieces there are, the more they take together.

[click] So every piece you add takes a little from every other piece. A model provider's guide puts it this way: models have an "attention budget" that they draw on when they read a large context. Every token is weighed against every other token, so the pairs grow much faster than the window, and as the window grows, the model's hold on them gets "stretched thin". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The weights of one step add up to one by construction: they come from a softmax, in the paper that introduced the transformer. https://arxiv.org/abs/1706.03762

The consultant again: one hour to read the folder, however thick it is. The thicker the folder, the less time for the one letter that matters.

Bridge: stands on its own. In the flow it fits after quality drops as the window fills, as one reason why.
