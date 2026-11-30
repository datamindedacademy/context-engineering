~2 min. What does the choice of the model change? The model decides which texts are close and which are far, and the search can only return what the model put close to the question. An example from another field, medicine. Two planes, as on the embedding slides: each text is a point. On the left, a general embedding model. Four terms: heart attack, heartburn, cardiac arrest, acid reflux. To a general model they look alike: three of them have "heart" or "cardiac" in them, and all four are about the chest. It puts them close together.

[click] Now a question in a doctor's words: "myocardial infarction". That is the medical name of a heart attack. A general model has seen the term rarely, so the question lands somewhere in the middle of the group, and the nearest text is heartburn. That is a near miss: a text close to the question that is not the answer.

[click] On the right, a medical model: an embedding model trained on medical text. It knows what the terms mean in the field. The same four texts now lie in two groups: heart attack and cardiac arrest are about the heart, heartburn and acid reflux are about the stomach.

[click] The same question now lands next to "heart attack". The similarities are better defined: the right text is clearly the nearest, and the texts about the stomach are clearly far away.

The planes are a drawing of the idea, not measured positions. Your own domain works the same way: code, law, finance, or the words of your company. You get such a model in two ways: a model that a provider made for the field, or a general model that you train further on your own texts. One published example of the gain: a small general model trained further on about 6,000 question and answer pairs of one domain went from 0.77 to 0.83 on a retrieval score. https://www.philschmid.de/fine-tune-embedding-model-for-rag [verify: read the numbers on the page]

The support agent has the same problem, and this part is measured. For "can I return a sweater that is too small", the exercise's general model puts the size guide 2nd and the returns rule 8th of the 44 policy pages: "sweater" and "too small" are about sizes. A search that returns the closest three never brings the rule into the window.

The price of a change: a new model means a new index. The vectors of two models do not fit together, so the question and the documents must use the same model, and every chunk is embedded again. In the exercise the model is one line of `knowledge.py`.

What you tune: which embedding model, for your languages and your domain. A public benchmark gives you a shortlist; your own questions on your own documents give the answer.

Bridge: meaning has a blind spot. Some words must match exactly, and that is the next component: the search method.
