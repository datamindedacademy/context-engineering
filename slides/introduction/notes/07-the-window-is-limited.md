~1.5 min. The context window, after a few steps of an agent. Three facts about it.

It has a fixed size. Every model can read only so much at once. The size is counted in tokens: a token is a short word or a piece of a longer word, about three quarters of an English word. Windows today hold a few hundred thousand tokens to a million. That sounds like a lot.

[click] But everything the agent does goes into it. The instructions and the tool list are there from the start. Then every tool call and every tool result, and one tool result can be thousands of tokens. A long task fills the window step by step.

[click] And the model reads all of it at every step, as you just saw. So each piece in the window costs you at every later step: time, money, and, as the next slide shows, the quality of the answer.

[click] So treat the window like gold. There is only so much of it, and it is worth a lot. You do not spend it on things the step does not need. That is the whole course: you want to give the agent more, more tools, more documents, more procedures, and each of them takes room in the window. Context engineering is how you give the agent what it needs and still protect the window.

(The rule of thumb for a token: https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them [verify: the link and the wording of the rule])

Bridge: what happens when the window fills up anyway? A benchmark measured it.
