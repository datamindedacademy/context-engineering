---
layout: default
outline: 29
label: 'Extras'
class: sm
clicks: 3
notes: rag/extras/notes/29-search-a-page-as-an-image.md
diagram:
  page: { cap: "SCANNED PAGE" }
  text: { cap: AS TEXT, step: read the text, note: the rows of the table are lost }
  image: { cap: AS AN IMAGE, note: one vector per patch, keep: the table stays as printed }
  result:
    cap: RANKS THE RIGHT PAGE
    image: { value: "81.3", label: page as an image }
    text: { value: "67.0", label: best text pipeline }
    note: ["score out of 100,", one benchmark]
---

# Embed a scanned page as an image to keep its tables

<RagPageAsImage />

<p class="sm-src" v-click="3">Source: Faysse et al., <a href="https://arxiv.org/abs/2407.01449">ColPali: Efficient Document Retrieval with Vision Language Models</a>, 2025</p>
