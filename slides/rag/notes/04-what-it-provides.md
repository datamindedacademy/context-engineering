~1.5 min. RAG is a trade, and both sides follow from the picture we just saw.

What it provides. A window that holds only what the step needs: a few short passages instead of about 31,000 tokens of documents, and a ticket about a late parcel does not carry the returns policy around. A source on every passage, so the reply can name the rule it used. And room for more documents: more past cases make the index bigger, not the window.

[click] What to keep in mind. You are limited by how accurate the search is. A passage the search does not return never reaches the window, and the model cannot ask for what it does not know exists. The index must change when the documents change. An index is the searchable copy of the documents that the search reads; how it is built comes in the next part. If a policy changes and the index does not, the agent finds the old rule. And whoever can write a document that gets indexed writes into the agent's window: a past case, a policy page, later perhaps a product review. A past case holds the customer's own words, so what a customer writes in a ticket can come back later as a passage the agent trusts.

Part 2 comes back to the first point: how to tune the search so that the right passage comes back. The second point comes back twice: in refining, where an old page that is still in the index comes first and a filter on its status drops it, and in Part 3, where keeping an index current is part of what it costs. The third you practise in advanced C of the exercise: you add one fake past case to the index and see whether it reaches the window and the reply.

Bridge: first, how RAG works inside, between the question and the passages.
