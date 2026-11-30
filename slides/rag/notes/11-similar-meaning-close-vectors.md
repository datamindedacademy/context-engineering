~1.5 min. The same plot, with all 16 words of the exercise notebook, so this is the picture you will see in step 2. The words form groups. Refund, money back and reimbursement sit together. So do parcel, package and delivery; sweater, jacket and T-shirt; kettle, toaster, blender and water cooler. Work, amazon and complaint sit in between. Words with a similar meaning get similar vectors, so they land close together.

[click] How similar two vectors are is one number, the similarity: 1 when the two vectors point the same way, lower when they do not. It is computed from all 384 numbers, with one multiplication. "Refund" and "money back" score 0.76.

[click] "Refund" and "kettle" score 0.51. With this model even unrelated texts score around 0.5, so a low value here means unrelated, and you never get zero. You compare the numbers with each other; one number alone says little.

(The positions are the notebook's PCA, step 2 of `exercises/1-rag/rag_pipeline.ipynb`, model BAAI/bge-small-en-v1.5, measured 27 November 2026. The similarities are the notebook's `similarity` function: 0.761 and 0.512.)

The consultant again: the assistant does not file pages by the words on them, but by what they are about, so pages on the same subject end up on the same shelf.

Bridge: the similarity works on sentences too, and a search is built on it.
