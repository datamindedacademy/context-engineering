~1.5 min. On the left, a query: "send the sweater back". On the right, the passage that answers it, from the returns policy: "You can return most items within 30 days of delivery."

[click] A search by exact words looks for documents that contain the words of the query. This passage contains none of them: no "send", no "sweater", no "back". The customer says "send back", the policy says "return". A search by exact words does not find it.

[click] A search by meaning compares what the texts mean, not which words they use. "Send the sweater back" and "return an item" mean nearly the same, so the passage comes out close to the query, and the search finds it. This is the search inside a RAG; how it knows what a text means is the question of the pipeline.

The catch is in the trade-off of this part: a search by meaning finds what the words miss, and it also finds what is close but wrong. Close in meaning is not the same as right. Keep that in mind for the end of this part.

The consultant again: you ask the assistant for "send back". An assistant who looks only for those words comes back empty; one who knows what you mean brings the page about returns.

Bridge: how does a search know what a text means? Through what happens to the documents before any search runs.
