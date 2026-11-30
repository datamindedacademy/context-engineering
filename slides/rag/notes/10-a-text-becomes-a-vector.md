~2 min. An embedding model is a model that reads a text and returns a list of numbers, a vector. Here the word "refund" goes in, and these numbers come out: minus 0.048, minus 0.023, 0.041, and so on, 384 numbers in all. These are the real numbers of the model of the exercise: small, English, about 70 MB, and it runs on your laptop. You cannot read meaning from one number. The 384 numbers together are a position: the place of this text in a space with 384 directions.

[click] Nobody can draw 384 directions, so the exercise notebook squeezes each vector into two numbers, an x and a y, and draws the text as a point. For "refund" they are minus 0.36 and 0.24. Follow the dashed lines: minus 0.36 on the x axis, 0.24 on the y axis. The plot loses a lot, 384 numbers became 2, and the search always uses all 384. The plot is only there so that you can see it.

[click] Two more words, through the same model and the same squeeze. "Money back" lands next to "refund". "Kettle" lands on the other side of the plot, right of the y axis. Nobody told the model that a refund and money back are the same thing: it learned that from its training text.

(Measured with the notebook, step 2 of `exercises/1-rag/rag_pipeline.ipynb`, model BAAI/bge-small-en-v1.5. "refund", first six numbers: -0.048, -0.023, 0.041, -0.008, -0.004, -0.031. The x and y are the notebook's PCA over its 16 words, measured 27 November 2026: refund -0.362, 0.242; money back -0.303, 0.258; kettle 0.305, 0.152.)

Bridge: three words. Now all the words of the notebook on the same plot.
