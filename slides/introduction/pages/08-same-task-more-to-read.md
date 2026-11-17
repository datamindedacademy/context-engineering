---
layout: default
outline: 8
label: 'Why not everything'
clicks: 4
---

# Same task, more to read, worse result

<div style="display: flex; gap: 2.4rem; align-items: flex-start; margin-top: 0.8rem">
  <figure class="ix-ev" style="width: 64%; margin: 0; flex: none">
    <div style="position: relative; overflow: hidden; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
      <img src="/images/intro/loca-bench-fig1.png" alt="Accuracy of seven models falling as the environment description grows from 8K to 256K tokens" style="width: 102.5%; max-width: none; border: none; border-radius: 0; box-shadow: none">
      <svg viewBox="0 0 1240 690" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 102.5%; height: 100%">
        <defs>
          <mask id="m-08">
            <rect width="1240" height="690" fill="#fff"/>
            <polyline points="157,190 191,197 256,256 385,301 514,345 643,376 1161,473" style="fill:none;stroke:#000;stroke-width:26;stroke-linejoin:round;stroke-linecap:round"/>
          </mask>
        </defs>
        <rect x="880" y="34" width="336" height="222" fill="#fff"/>
        <rect width="1240" height="690" mask="url(#m-08)" :style="{ fill: '#fff', opacity: $clicks >= 1 ? 0.78 : 0, transition: 'opacity 0.4s' }"/>
        <g v-click="1"><circle cx="157" cy="190" r="26" style="fill:none;stroke:#543edc;stroke-width:6"/><text x="157" y="142" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">8K</text></g>
        <g v-click="2"><circle cx="1161" cy="473" r="26" style="fill:none;stroke:#543edc;stroke-width:6"/><text x="1161" y="425" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">256K</text></g>
      </svg>
    </div>
    <figcaption>agent benchmark, 2026</figcaption>
  </figure>
  <div style="flex: 1">
    <div v-click="1">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 44px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 1 ? '#8a88a3' : '#543edc' }">72%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">8K tokens to read</div>
    </div>
    <div v-click="2" style="margin-top: 0.7rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 44px; line-height: 1; transition: color 0.4s" :style="{ color: $clicks > 2 ? '#8a88a3' : '#543edc' }">21%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">256K tokens, same tasks</div>
    </div>
    <div v-click="3" style="margin-top: 1rem">
      <div class="ix-cap" :style="{ color: $clicks > 3 ? '#8a88a3' : '#543edc' }">CONTEXT ROT</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.25; color: #080635; margin-top: 4px">Fits in the window is not the same as works.</div>
    </div>
    <div v-click="4" style="margin-top: 1rem">
      <div class="ix-cap">A BIGGER WINDOW</div>
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 30px; line-height: 1.1; color: #543edc; margin-top: 4px">85% → 26%</div>
      <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">128K → 1M tokens</div>
      <div style="font-size: 13px; color: #8a88a3; margin-top: 2px">a provider's model card, 2026</div>
    </div>
  </div>
</div>

<!--
It has been measured. This comes from a 2026 benchmark for agents. The tasks stay exactly the same; the only thing that grows is the background the agent has to read about the systems it works in: more of it, same job. Each line is one model. Left, little to read; right, a lot. Every line falls.

[click] Follow the line with the rings on it. With about eight thousand tokens to read, a strong model at the time of the study solves seventy-two percent of the tasks.

[click] With two hundred fifty-six thousand tokens, the same model on the same tasks solves twenty-one percent. In the authors' words: performance drops sharply even though the underlying task does not change.

[click] This has a name: context rot. And the input still fit in the model's window. Fits in the window is not the same as works. An earlier study of eighteen models found the same thing on much simpler tasks: every one of them got worse as its input grew.

[click] Windows keep getting bigger, but a bigger window is more room for the same problem. One provider reports this for its own 2026 model, on a test of finding things hidden in a long input: about eighty-five out of a hundred at up to a hundred twenty-eight thousand tokens, about twenty-six at a million. A bigger desk lets you pile higher; it doesn't make the pile easier to read. And a fuller desk is also slower and costs more, because all of it is read again at every turn. But why would more reading make it worse?
-->
