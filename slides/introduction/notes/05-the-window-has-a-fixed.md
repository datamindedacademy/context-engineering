The model reads this pile at turn three: the instructions, the tool list, the trip request and two search results.

[click] The model can only read so much at once. That limit is the context window: everything the model reads at one turn has to fit in it. So the desk has a fixed size. When the pile reaches the top, something has to leave before the next turn, and the moves later in this chapter decide what.

[click] Its size is counted in tokens. A token is a piece of a word: a short word is one token, a long word is a few. Each model cuts words its own way.

[click] For a sense of scale, a page of text is very roughly a thousand tokens. A window of two hundred thousand tokens holds about two hundred pages, and a window of a million tokens about a thousand. The page count is our own rounding from a model provider's glossary, which gives about three and a half characters per token. Source: https://platform.claude.com/docs/en/about-claude/glossary.

[click] Everything counts against it: the instructions, the tool list, every call and every tool result. Because the window is limited, we call it a budget: everything you put in spends some of it. An agent spends that budget fast, because it reads far more than it writes.
