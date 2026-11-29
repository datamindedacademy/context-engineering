~2 min. Not every document is clean text. Many arrive as scans or PDFs: a page with a heading, a few lines, and a table. Think of a size table on a clothing page, if the store's size guide came as scanned pages from the supplier. This is a what if: the store's own policies are plain text.

[click] The usual way: read the text off the page, with OCR, software that turns a page image into characters, then cut it into chunks and embed them, as in Part 2. Each step can fail, and a table read as text becomes one long line of words and numbers. The rows are lost: a number no longer belongs to its size.

[click] The other way: embed the page as an image. A model that reads images cuts the page into small patches and gives each patch a vector. No OCR and no chunking: the table, the chart and the layout stay as printed. At search time the query is matched against the patch vectors of each page, and the best pages come back as images, for a model that reads images.

[click] On their own benchmark of document pages, the authors of one such model, ColPali, ranked the right pages higher than the best text pipeline: an average score of 81.3 against 67.0, out of 100 (nDCG@5: how high the right pages rank among the first five). The best text pipeline read the text and captioned the figures, then embedded it. Source: Faysse et al., ColPali, table 2: https://arxiv.org/abs/2407.01449

The cost is storage and search work: one vector per patch, about a thousand per page, instead of one per chunk; the paper reports about 257 KB per page. And one benchmark, by the authors of the method: test on your own pages.

A photocopy keeps the table; retyping it by hand loses the columns.

Where it fits, if you bring it into the flow: in Part 2, after embedding, for a set of documents that holds scans or tables.
