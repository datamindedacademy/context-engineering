<!-- Skills, method ("Loading a skill is an ordinary file read"). Draws the slide (HTML); the words come from the page's frontmatter `diagram:`.
  Left: the published figure, cropped to the conversation, with a violet frame on the part of the current click. Right: one step per click.
  Clicks: 1 the tool that runs code reads SKILL.md (frame on the first call), 2 then it follows the link to forms.md (frame on the second call),
  3 the takeaway. A step turns grey once the next click is said. The image, its crop and the frame positions stay here.
  diagram: alt (the image's alt text), read { cap, text }, follow { cap, text }, takeaway. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <div style="display: flex; gap: 2.2rem; align-items: flex-start; margin-top: 0.4rem">
    <figure class="ix-ev" style="width: 560px; margin: 0; flex: none">
      <div style="position: relative; overflow: hidden; width: 560px; height: 329px; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
        <img src="/images/skills/skill-context-window.png" :alt="t.alt" style="position: absolute; left: -298px; top: -275px; width: 1157px; max-width: none; border: none; border-radius: 0; box-shadow: none">
        <svg viewBox="425 392 799 470" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%">
          <rect v-if="clicks === 1" x="522" y="572" width="700" height="134" rx="14" style="fill:none;stroke:#543edc;stroke-width:5" />
          <rect v-if="clicks === 2" x="522" y="714" width="700" height="142" rx="14" style="fill:none;stroke:#543edc;stroke-width:5" />
        </svg>
      </div>
    </figure>
    <div style="flex: 1; padding-top: 1.6rem">
      <div v-click="1">
        <div class="ix-cap" :style="{ color: clicks > 1 ? '#8a88a3' : '#543edc' }">{{ t.read.cap }}</div>
        <div style="font-size: 21px; line-height: 1.3; margin-top: 4px; transition: color 0.4s" :style="{ color: clicks > 1 ? '#8a88a3' : '#080635' }">{{ t.read.text }}</div>
      </div>
      <div v-click="2" style="margin-top: 1.2rem">
        <div class="ix-cap" :style="{ color: clicks > 2 ? '#8a88a3' : '#543edc' }">{{ t.follow.cap }}</div>
        <div style="font-size: 21px; line-height: 1.3; margin-top: 4px; transition: color 0.4s" :style="{ color: clicks > 2 ? '#8a88a3' : '#080635' }">{{ t.follow.text }}</div>
      </div>
      <div v-click="3" style="margin-top: 1.6rem">
        <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 26px; line-height: 1.25; color: #543edc">{{ t.takeaway }}</div>
      </div>
    </div>
  </div>
</template>
