---
layout: default
outline: 7
label: 'The core idea'
clicks: 5
---

# Five knobs

<div style="width: 700px; margin: 44px auto 0"><RagPipe grey halves :lit="$clicks" :knob="$clicks" /></div>

<!--
The pipeline stays in grey, with the two challenges over its halves. A knob is one of those places, where you change how the pipeline works. The knobs come in the order a question meets them.

[click] Knob one sits on the travel documents: make them easy to search.

[click] Knob two sits on the way from the question to the retriever: search in the right direction.

[click] Knob three sits on the way from the retriever to the generator: pass on only the relevant passages. The first three serve the retriever.

[click] Knob four sits on the generator: give it the right goal.

[click] Knob five sits on the way out: check that the answer is relevant. The last two serve the generator. Turn one knob at a time, and measure each change on a set of your own questions whose answers you know. A useful system needs all five knobs within reach; a ready-made search that hides them sets a ceiling on how good the answers can get. [speaker: optional, one sentence on a project where the team tuned these knobs, no client name] Knob one turns first, before any question is asked, when the documents are prepared.
-->
