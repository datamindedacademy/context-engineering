---
layout: default
outline: 12
label: 'Knob 4'
clicks: 4
---

# Give the generator the right goal

<RagPipe :knob="4" small />

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <text x="0" y="100" class="dg-cap">WINDOW</text>
  <rect x="0" y="110" width="300" height="230" rx="12" class="dg-window"/>
  <path d="M300 190 H384" class="dg-line" marker-end="url(#arr-r12)"/>
  <IxGlyph kind="agent" :x="420" :y="190" :s="2.4" />
  <text x="420" y="242" text-anchor="middle" class="dg-b">generator</text>
  <g v-click="1">
    <text x="316" y="300" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">INSTRUCTIONS</text>
    <g class="dg-slab"><rect x="12" y="254" width="276" height="74" rx="5"/></g>
    <text x="24" y="276" style="font-size:14px">Answer from the passages.</text>
    <text x="24" y="296" style="font-size:14px">If they don't hold the answer, say so.</text>
    <text x="24" y="316" style="font-size:14px">Name the source of each claim.</text>
  </g>
  <g v-click="2">
    <g class="dg-slab"><rect x="12" y="210" width="276" height="38" rx="5"/><rect x="12" y="166" width="276" height="38" rx="5"/></g>
    <text x="24" y="234">passage</text>
    <text x="24" y="190">passage</text>
    <g style="fill:#fff;stroke:#b4b2c6;stroke-width:1.2"><rect x="150" y="218" width="130" height="22" rx="4"/><rect x="112" y="174" width="168" height="22" rx="4"/></g>
    <text x="215" y="234" text-anchor="middle" class="dg-note" style="font-size:13px">passport · current</text>
    <text x="196" y="190" text-anchor="middle" class="dg-note" style="font-size:13px">saved guide · entry rules</text>
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab'"><rect x="12" y="122" width="276" height="38" rx="5"/><text x="150" y="146" text-anchor="middle">question</text></g>
    <text x="316" y="146" class="dg-note">last, after the passages</text>
  </g>
  <g v-click="3">
    <text x="560" y="84" :class="$clicks === 3 ? 'dg-cap dg-violet' : 'dg-cap'">IMAGES</text>
    <rect x="560" y="96" width="250" height="112" rx="6" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <rect x="574" y="110" width="48" height="58" rx="4" style="fill:#e4e3ec"/>
    <text x="636" y="122" class="dg-cap">PASSPORT</text>
    <g style="fill:#e4e3ec"><rect x="636" y="134" width="150" height="6" rx="3"/><rect x="636" y="148" width="120" height="6" rx="3"/><rect x="636" y="162" width="100" height="6" rx="3"/></g>
    <text x="574" y="194" style="font-size:14px">Date of expiry 14 MAR 2031</text>
    <path d="M556 152 C 510 152, 490 176, 456 184" class="dg-line" :class="{ v: $clicks === 3 }" :marker-end="$clicks === 3 ? 'url(#arrv-r12)' : 'url(#arr-r12)'"/>
  </g>
  <g v-click="4">
    <text x="560" y="262" class="dg-cap dg-violet">FINE-TUNING</text>
    <g class="dg-slab-s"><rect x="560" y="272" width="308" height="30" rx="5"/><text x="714" y="292" text-anchor="middle" style="font-size:14px">training on your domain: rarely first</text></g>
  </g>
</svg>

<p v-click="2" class="sm-src">Anthropic, Prompting best practices, 2026<span v-click="3"> · Faysse et al., ColPali, ICLR 2025</span></p>

<!--
Knob four works on what the generator receives, and on what it is told to do with it.

[click] The instructions give the generator its goal for this step: answer from the passages; if they don't hold the answer, say so; name the source of each claim. Without the second line, the model fills the gaps from training, and the general guess comes back. With the third, the traveller can check the answer, and you can see which search went wrong. The planning skill gives the trip planner its procedure; these lines give the generator its goal when it answers from documents. They work like a note on the desk: answer only from these cards, and say which card each fact comes from.

[click] The window fills from the bottom: the instructions, then the passages, each with its source tag, and the question last, on top. The model reads the middle of a long window worst. One model provider advises putting long documents early in the prompt, before the question (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).

[click] Many travel documents are scans. A passport is a scanned page, and a table read as loose text loses its rows. A model that reads images can take the page as it is, with the date of expiry where the passport prints it. The search gains too. One published test embedded whole pages as images and found the right page more often than the best text pipeline, 0.81 against 0.67 on a scale from 0 to 1 (https://arxiv.org/abs/2407.01449). A photocopy keeps the table, and retyping it loses the columns.

[click] Fine-tuning trains the model on your own domain. It is rarely the first knob to turn. One knob is left, on the answer itself, after the generator writes it.
-->
