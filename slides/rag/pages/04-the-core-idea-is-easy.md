---
layout: default
outline: 4
label: 'The core idea'
clicks: 3
---

# The core idea is easy

<div style="width: 700px; margin: 44px auto 0"><RagPipe :stage="$clicks" /></div>

<p v-click="3" class="sm-src">Lewis et al., Retrieval-Augmented Generation, NeurIPS 2020</p>

<!--
Draw it on its own for now, outside the trip planner: one question in, one answer out. Later in the chapter it becomes one of the trip planner's tools. The drawing starts with the chat everyone knows: a question goes to the model, and the model writes an answer from training, the general guess. In this chapter the model that writes the answer is called the generator.

[click] Retrieval puts a retriever in front of it. The retriever searches the travel documents and returns the k passages closest to the question. Top-k is that number k. The documents were prepared once, beforehand; how comes later in the chapter. A librarian does the retriever's job: she takes the request, fetches the folders from the filing cabinet that look closest, and lays them on the desk.

[click] The passages go to the generator, and the question goes straight to the generator too. Both go into the generator's window together. The generator writes the answer from what lies on the desk. This runs on every question.

[click] The three steps give the pattern its name: retrieve, augment, generate. Augment means adding the passages to the window next to the question. Retrieval-augmented generation, RAG, comes from a 2020 paper by Lewis and colleagues (https://arxiv.org/abs/2005.11401). The literature calls this plain form naive RAG (Gao and colleagues, https://arxiv.org/abs/2312.10997). This librarian treats every request the same way: one lookup, and the folders go on the desk. Further on, the generator also decides what to search for. For the retriever, closest means closest in meaning.
-->
