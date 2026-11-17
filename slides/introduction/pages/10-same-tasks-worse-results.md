---
layout: default
outline: 10
label: 'Why not everything'
clicks: 4
---

# Same tasks, worse results with more to read

<div style="display: flex; gap: 2.4rem; align-items: flex-start; margin-top: 0.8rem">
  <figure class="ix-ev" style="width: 64%; margin: 0; flex: none; position: relative">
    <div style="position: absolute; left: -26px; top: 0; height: 92%; display: flex; justify-content: center; align-items: center; writing-mode: vertical-rl; transform: rotate(180deg); font-size: 14px; color: #8a88a3; white-space: nowrap">tasks solved</div>
    <div style="position: relative; overflow: hidden; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
      <img src="/images/intro/loca-bench-fig1.png" alt="Accuracy of seven models falling as the environment description grows from 8K to 256K tokens" style="width: 102.5%; max-width: none; border: none; border-radius: 0; box-shadow: none">
      <svg viewBox="0 0 1240 690" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 102.5%; height: 100%">
        <defs>
          <mask id="m-10">
            <rect width="1240" height="690" fill="#fff"/>
            <polyline points="157,190 191,197 256,256 385,301 514,345 643,376 1161,473" style="fill:none;stroke:#000;stroke-width:14;stroke-linejoin:round;stroke-linecap:round"/>
          </mask>
        </defs>
        <rect x="880" y="34" width="336" height="222" fill="#fff"/>
        <rect width="1240" height="690" mask="url(#m-10)" :style="{ fill: '#fff', opacity: $clicks >= 1 ? 0.78 : 0, transition: 'opacity 0.4s' }"/>
        <polyline v-click="1" points="157,190 191,197 256,256 385,301 514,345 643,376 1161,473" style="fill:none;stroke:#543edc;stroke-width:5;stroke-linejoin:round"/>
        <g v-click="1"><circle cx="157" cy="190" r="26" style="fill:none;stroke:#543edc;stroke-width:6"/><text x="157" y="142" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">8K</text></g>
        <g v-click="2"><circle cx="1161" cy="473" r="26" style="fill:none;stroke:#543edc;stroke-width:6"/><text x="1161" y="425" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">256K</text></g>
      </svg>
    </div>
    <div style="font-size: 14px; color: #8a88a3; text-align: center; margin-top: 2px">tokens to read: 8K → 256K</div>
  </figure>
  <div style="flex: 1">
    <div v-click="1">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 36px; line-height: 1.1; transition: color 0.4s" :style="{ color: $clicks > 2 ? '#8a88a3' : '#543edc' }">{{ $clicks >= 2 ? '72% → 21%' : '72%' }}</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">{{ $clicks >= 2 ? '8K → 256K tokens, same tasks' : '8K tokens to read' }}</div>
    </div>
    <div v-click="3" style="margin-top: 1.2rem">
      <div class="ix-cap" :style="{ color: $clicks > 3 ? '#8a88a3' : '#543edc' }">CONTEXT ROT</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.25; color: #080635; margin-top: 4px">Everything fits, and the answers still get worse.</div>
    </div>
    <div v-click="4" style="margin-top: 1.2rem">
      <div class="ix-cap">A BIGGER WINDOW</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 36px; line-height: 1.1; color: #543edc; margin-top: 4px">85% → 26%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">finding hidden items, 128K → 1M tokens</div>
    </div>
  </div>
</div>

<p class="sm-src">Zeng et al., LOCA-bench, ICML 2026 · Chroma, Context Rot, 2025 · Google DeepMind, Gemini 3.1 Pro model card, 2026</p>

<!--
A 2026 benchmark for agents keeps the tasks exactly the same and grows only the background: the description of the systems the agent works in, which it has to read. Each line is one model. On the left there is little to read, on the right a lot, and every line falls. Source: https://arxiv.org/abs/2602.07962.

[click] Follow the violet line. With about eight thousand tokens to read, a strong model at the time of the study solves seventy-two percent of the tasks.

[click] With two hundred fifty-six thousand tokens, the same model on the same tasks solves twenty-one percent. In the authors' words, performance drops sharply even though the underlying task does not change.

[click] The input still fit in the model's window, and the answers got worse anyway. A 2025 study of eighteen models gave this a name: context rot. Every model got worse as its input grew, even on simple tasks. Source: https://www.trychroma.com/research/context-rot.

[click] A bigger window doesn't remove the problem. One model provider reports this for its own 2026 model, on a test of finding things hidden in a long input: about eighty-five out of a hundred at up to a hundred twenty-eight thousand tokens, about twenty-six at a million. Source: https://deepmind.google/models/model-cards/gemini-3-1-pro/. A bigger desk lets you pile higher, and the pile is no easier to read. A fuller desk is also slower and costs more, because all of it is read again at every turn. The reason more to read gives worse answers lies in how the model reads its input.
-->
