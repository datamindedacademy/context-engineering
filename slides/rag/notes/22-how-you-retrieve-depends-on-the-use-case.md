~2 min. RAG means retrieve, then generate. How you retrieve depends on what the agent looks for. Three columns: what it looks for, how it retrieves, what comes back. The first row is this chapter. The support agent gets a question in the customer's words, "send the sweater back", and the policy says "return". The words differ, so it searches by meaning, over an index of vectors, and a passage of the returns policy comes back.

[click] A coding agent has another use case. It looks for an exact name: a class, a function, a file, an error message. Here it wants to know where the class UserSession is defined. A name is either in a file or it is not, so the agent searches the files for the exact text, with grep. It needs no embedding model and no index, and there is nothing to rebuild when the code changes: the search reads the files as they are now. What comes back is a file and a line. A model provider describes its own coding agent this way: it finds files with plain search tools such as glob and grep, just in time, which avoids the problem of a stale index. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

[click] Both are RAG: something retrieves, the result goes into the window, the model generates from it. You choose the components of Part 2 for your use case.

The same holds inside the support agent. A customer writes about an earlier return, on order 2050. That is an exact field, like the class name. On the exercise index, the search by meaning puts that past case about 60th (57th of 203): one order number looks like any other to an embedding model. A text search for "2050" over the past case files finds exactly that one file. So an exact name, number, date or status needs an exact search: a text search over the files, a query on a database, or a filter on a field. Part 2 had the middle way, hybrid search, for a query that has both. (Measured on the exercise index, no model involved: `exercises/1-rag/knowledge.py`, table `past_cases`, the query "order 2050", 27 November 2026.)

[speaker: your team's practice: a SQL filter on metadata, then the semantic search.]

The consultant again: you ask for file 2050. The assistant reads the number on the folder; it does not need to understand what the file is about.

Bridge: back to the ticket from the start of the chapter, with the search in place.
