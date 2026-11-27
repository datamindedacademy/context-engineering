~2 min. A second reason not to use the index: you know the exact name of what you need. A customer writes about an earlier return, on order 2050. The agent needs that one past case. The query is an exact field: an order number.

[click] The search by meaning, over the 200 or so past cases. The top three are a price drop, another price drop, and a double charge. The case of order 2050 comes about 90th (88th in the exercise). Two reasons. A number carries little meaning to an embedding. And here the number is not even in the text: the order number is a field in the case's header, and the index embeds only the text. (Measured with the exercise's search, no model involved: `store/search.py`, the query "order 2050" over the past cases.)

[click] A plain search: an exact match on the order field. One result, the right one, the only case with that number. In the exercise data a text search for "2050" over the past case files finds exactly that one file. No embedding, no index, nothing to rebuild when a case is added: the search reads the files as they are now. This is "do in code what needs no model" from the introduction, and it is still load it just in time: only the one case enters the window.

[click] So an exact name, number, date or status needs no index: a text search over the files, a query on a database, or a filter on a field. A model provider describes its own coding agent this way: it finds files with plain search tools just in time, which avoids the problem of a stale index. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The index is for the other case: you know what you mean, not what it is called. Part 2 had the middle way, hybrid search, for a query that has both.

[speaker: your team's practice: a SQL filter on metadata, then the semantic search.]

The consultant again: you ask for file 2050. The assistant reads the number on the folder; it does not need to understand what the file is about.

Bridge: two alternatives and the index. Which one fits a given set of documents?
