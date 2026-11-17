---
layout: default
outline: 11
label: 'Images and docs'
clicks: 2
---

# Embed the page as an image

<div style="display: flex; gap: 2.4rem; align-items: flex-start; margin-top: 0.8rem">
  <figure class="ix-ev" style="width: 64%; margin: 0; flex: none">
    <img src="/images/rag/colpali-2025-page-image-cropped.png" alt="The page image goes to a vision encoder and a language model, which return one vector for each patch">
    <figcaption>a 2025 document-retrieval paper, figure 1, cropped</figcaption>
  </figure>
  <div style="flex: 1">
    <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 24px; line-height: 1.2; transition: color 0.4s" :style="{ color: $clicks > 0 ? '#8a88a3' : '#080635' }">No OCR, no chunking</div>
    <div style="font-size: 15px; color: #8a88a3; margin-top: 4px">one vector for each patch of the page</div>
    <div v-click="1" style="margin-top: 1.2rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 44px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 1 ? '#8a88a3' : '#543edc' }">0.81</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">page image</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 30px; line-height: 1; color: #8a88a3; margin-top: 0.6rem">0.67</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">best text pipeline</div>
      <div style="font-size: 14px; color: #8a88a3; margin-top: 4px">retrieval score, 0 to 1 · document benchmark</div>
    </div>
    <div v-click="2" style="margin-top: 1.2rem">
      <div class="ix-cap">THE COST</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 24px; line-height: 1.2; color: #543edc; margin-top: 4px">Many vectors per page</div>
    </div>
  </div>
</div>

<!--
ColPali is one example of image embeddings for documents. A PDF page is text and layout at the same time. The usual chain for a PDF is OCR, software that reads the characters off a page image, then layout detection, captions, chunking, embedding. Each step can fail, and a table read as loose text loses its meaning. Take the table of cover limits in the traveller's policy, often a scanned page: read as loose text, the limits no longer belong to their rows. ColPali applies the patches of the image encoder to the whole page: the page image is split into patches, and each patch gets a vector. There is no OCR and no chunking, so tables, charts and layout stay. A question is matched against the patch vectors of each page.

[click] The result: on the ViDoRe benchmark, ColPali beat the best text pipeline, 0.81 to 0.67. The score is nDCG@5: a score from 0 to 1 for how high the right pages rank in the first five results (average nDCG@5; table 2 of the paper gives 81.3 and 67.0, the figure rounds the text pipeline to 0.66).

[click] The cost is storage: many vectors per page instead of one per chunk. Sources: https://arxiv.org/abs/2407.01449 · https://huggingface.co/blog/manu/colpali So far the pipeline searched once, before the model saw the question. The trip planner can decide that itself.
-->
