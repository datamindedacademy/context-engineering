~1.5 min. The search brought two passages into the window: the returns policy and the return labels policy. The search tool does not decide what the model does with them. The instructions do. Without a line on it, the model mixes the passages with what it knows about stores in general, and that is where the generic reply came from at the start of the chapter: 14 days, check the policy page.

[click] First line: answer only from the passages. One model provider's guide on hallucinations calls this "external knowledge restriction": "Explicitly instruct Claude to only use information from provided documents and not its general knowledge." https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations

[click] Second line: name the source of each claim. The same guide: "Make Claude's response auditable by having it cite quotes and sources for each of its claims." The search already returns each passage with its source, so this line costs almost nothing. You can check the reply, and when it is wrong you can see which passage misled it.

[click] Third line: when the passages do not hold the answer, search again, or say so. The guide's first advice is to "Explicitly give Claude permission to admit uncertainty." For an agent with a search tool, "I don't know" has a better next step: a second search. In the exercise's cracked vacuum ticket, the answer needs three rules from three pages, and the first passage often names the next rule; a line like this one is what makes the agent search for it instead of guessing. (Exercise: `rag_exercises.md`, Advanced B.) This is still load it just in time: the agent loads the second rule only when the first search did not hold it.

Think of an exam with an open book: answer from the book, give the page, and when the page is not there, look again rather than guess.

Where it fits, if you bring it into the flow: in Part 3, after the repaired ticket, or as a rule in Part 2 (the instructions are part of a good RAG too).
