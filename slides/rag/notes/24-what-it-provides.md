~1.5 min. Before the takeaways, the pros and the cons of RAG in one picture. You have now seen each of them.

What it provides. A window that holds only what the question needs: a few short passages instead of about 31,000 tokens of documents, and a ticket about a late parcel does not carry the returns policy around. A source for every passage, so the reply can name the rule it used. And the documents can grow: more past cases make the index bigger, and the window stays small.

[click] What to keep in mind. The search must find the right passage. A passage the search does not return never reaches the window, and the model cannot ask for what it does not know exists. When a document changes, you must index it again. If a policy changes and the index does not, the agent finds the old rule. The third point is data poisoning: someone puts a false document among yours, the search retrieves it, and the agent trusts it like any other passage. Whoever can write a document that gets indexed writes into the agent's window: a past case, a policy page, later perhaps a product review. A past case holds the customer's own words, so what a customer writes in a ticket can come back later as a passage the agent trusts.

You saw the first point in Part 2: the four components are how you make the search find the right passage. You saw the second with the old 14-day page, which was still in the index and came first. The third you practise in advanced C of the exercise: you add one fake past case to the index and see whether it reaches the window and the reply.

Bridge: four things to take home.
