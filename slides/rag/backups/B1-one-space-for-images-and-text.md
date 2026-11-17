---
layout: default
outline: 10
label: 'Images and docs'
clicks: 2
---

# One space for images and text

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g style="fill:#fff;stroke:#080635;stroke-width:2;stroke-linejoin:round;stroke-linecap:round">
    <rect x="40" y="70" width="110" height="68" rx="4"/>
    <path d="M40 98 H150" style="fill:none"/>
    <path d="M40 118 C 58 110, 72 126, 90 118 S 122 110, 150 118" style="fill:none"/>
  </g>
  <text x="95" y="160" text-anchor="middle" class="dg-note">photo · past trip</text>
  <path d="M154 104 H224" class="dg-line" marker-end="url(#arr-r10)"/>
  <g class="dg-slab"><rect x="230" y="80" width="150" height="48" rx="8"/><text x="305" y="109" text-anchor="middle">image encoder</text><rect x="230" y="232" width="150" height="48" rx="8"/><text x="305" y="261" text-anchor="middle">text encoder</text></g>
  <path d="M305 132 V228" class="dg-line g dash"/>
  <text x="315" y="184" class="dg-note">trained together</text>
  <text x="456" y="22" class="dg-cap">ONE VECTOR SPACE</text>
  <path d="M440 30 V300 H848" class="dg-line g"/>
  <circle cx="800" cy="70" r="6" style="fill:#dcdbe8"/>
  <text x="786" y="75" text-anchor="end" style="font-size:14px;fill:#8a88a3">insurance clause</text>
  <circle cx="500" cy="268" r="6" style="fill:#dcdbe8"/>
  <text x="512" y="273" style="font-size:14px;fill:#8a88a3">tram route</text>
  <path d="M380 104 L662 138" class="dg-line" marker-end="url(#arr-r10)"/>
  <circle cx="676" cy="140" r="7" style="fill:#080635"/>
  <text x="690" y="145" class="dg-b" style="font-size:14px">photo · past trip</text>
  <g v-click="1">
    <rect x="20" y="232" width="180" height="48" rx="6" class="ix-tag"/>
    <text x="34" y="252" class="dg-b" style="font-size:14px">Which hotel had</text>
    <text x="34" y="270" class="dg-b" style="font-size:14px">the view of the river?</text>
    <path d="M200 256 H224" class="dg-line" marker-end="url(#arr-r10)"/>
    <path d="M380 256 L640 186" :class="$clicks > 1 ? 'dg-line' : 'dg-line v'" :marker-end="$clicks > 1 ? 'url(#arr-r10)' : 'url(#arrv-r10)'"/>
    <circle cx="654" cy="182" r="8" :style="{ fill: $clicks > 1 ? '#080635' : '#543edc' }"/>
    <text x="668" y="198" class="dg-b" :class="{ 'dg-violet': $clicks === 1 }" style="font-size:14px">question</text>
  </g>
  <text x="848" y="322" text-anchor="end" class="dg-note">redrawn after a 2021 image and text paper · invented photo, positions illustrative</text>
  <g v-click="2">
    <text x="20" y="364" class="dg-serif dg-violet" style="font-size:22px">The other way: caption each image, then embed the caption as text.</text>
  </g>
</svg>

<!--
The travel documents are not only text. A photo from a past trip is an image; the policy's table of cover limits is a table inside a PDF. The type of data decides how the chunk and embed steps work. The rest of the pipeline stays the same. This is the same idea as the embeddings part, for images. A multimodal embedding model has two encoders, one for images and one for text, that map into one vector space.

[click] An image and the sentence that describes it land close together, so a text question can find an image with the same nearest-neighbour search. "Which hotel had the view of the river?" lands next to the photo. CLIP (OpenAI, 2021) is the classic example: it was trained on 400 million image and text pairs to predict which caption goes with which image. An image encoder does not read pixels one by one. It splits the image into patches, for example 16 by 16 pixels, and embeds each patch (ViT, Dosovitskiy et al. 2021). Patches are the chunks of an image.

[click] There are two ways to put images in a RAG index. One: caption each image with a vision model and embed the caption as text. This works with the text pipeline you already have, but the search only sees what the caption says. Two: embed the image itself with a multimodal model. The search sees the image, but the index needs that model for documents and questions. Sources: https://arxiv.org/abs/2103.00020 · https://arxiv.org/abs/2010.11929 A PDF page is text and layout at the same time. The same idea works on a whole page.
-->
