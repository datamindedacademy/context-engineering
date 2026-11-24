~2 min. In the corner, the pipeline we just built. A first RAG is easy to build: a library for the embedding model, one for the index, a few lines to cut the documents. In the exercise notebook you build it in five steps, with one line to write in each.

Now ask it something, over the policies: "can I return a sweater that is too small".

[click] The closest chunk comes from the size guide: "If a size does not fit, the customer can return the item and order another size." Sweater, size, return: it is very close to the query. And it is a valid, current page.

[click] The chunk that answers comes only seventh: the returns policy, 30 days of delivery, tags still attached. A search that returns the closest three never brings it into the window.

[click] This is a near miss: a chunk that is close in meaning to the query and is not the answer. The size guide talks about sweaters and returns, but it holds no time limit; its next line even says "see the returns policy for the time limit". It is not wrong, it is just not the rule this ticket needs. (Measured on the exercise index, no model involved, policies only: `store/search.py`. The exercise's own query, "return window for clothing", also puts the size guide first and the returns policy second.)

This is the trade-off of this part, the other side of search by meaning: it finds what the words miss, and it finds what is close but not the answer. The model trusts what the search returns: it cannot ask for the page it does not know exists.

The consultant again: you ask for the rule on sending back a sweater, and the assistant brings the size chart first, because it is the page that talks most about sweaters.

Bridge: so building a RAG is the easy part. The work is in making it return the passage that answers, and not the near miss. That is Part 2.
