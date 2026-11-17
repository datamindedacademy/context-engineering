---
layout: default
outline: 11
label: 'Knobs 1 to 3'
clicks: 3
---

# Fewer failed retrievals

<RagPipe :knob="$clicks" small />

<div style="display: flex; gap: 2rem; align-items: flex-start; margin-top: -0.4rem">
  <figure class="ix-ev" style="width: 66%; margin: 0; flex: none">
    <div style="overflow: hidden; background: #fff; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
      <svg viewBox="320 46 1570 840" style="display: block; width: 100%">
        <image href="/images/rag/contextual-retrieval-results.png" x="0" y="0" width="2000" height="1125"/>
        <rect x="612" y="170" width="470" height="800" style="fill:#fff;opacity:0.78"/>
        <circle :cx="[493, 1250, 1485, 1720][$clicks]" :cy="[116, 372, 481, 596][$clicks]" r="58" style="fill:none;stroke:#543edc;stroke-width:9;transition:cx 0.4s, cy 0.4s"/>
      </svg>
    </div>
    <figcaption>failed retrievals: the right passage is not in the top 20</figcaption>
  </figure>
  <div style="flex: 1; margin-top: 84px">
    <div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 0 ? '#8a88a3' : '#543edc' }">5.7%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">embeddings alone</div>
    </div>
    <div v-click="1" style="margin-top: 0.5rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 1 ? '#8a88a3' : '#543edc' }">3.7%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">knob 1 · context per chunk</div>
    </div>
    <div v-click="2" style="margin-top: 0.5rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 2 ? '#8a88a3' : '#543edc' }">2.9%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">knob 2 · + keyword search</div>
    </div>
    <div v-click="3" style="margin-top: 0.5rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; color: #543edc">1.9%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">knob 3 · + reranking</div>
    </div>
  </div>
</div>

<p class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>

<!--
The model provider measured, on its own sets of documents and questions, how often the right passage was missing from the top 20 results. Follow one path through the chart; the two faded bars after the first one belong to another path. On the chart, contextual embedding is context per chunk, and BM25 is keyword search. With embeddings alone, the right passage was missing for 5.7 questions in a hundred.

[click] With context per chunk, from knob one: 3.7.

[click] With keyword search added, from knob two: 2.9.

[click] With reranking, from knob three: 1.9. That is about two thirds fewer failed retrievals than embeddings alone. Each step is measured on top of the steps before it, so no single technique earned the whole gain. These are the provider's own sets, and your documents and questions will give their own numbers. Source: https://www.anthropic.com/news/contextual-retrieval With the right passages in the window, the second challenge starts: the generator has to use them well.
-->
