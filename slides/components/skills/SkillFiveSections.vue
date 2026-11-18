<!-- Skills, the repair ("Five sections, one description"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The trip window of "The instructions grow" in soft tones (SkillWindow, SkillSections), with the tool list and a short question on top
  and the "read on every turn" bracket. Clicks: 1 the five sections leave, the skill description takes their place, the stack drops and the bracket
  shrinks (violet at this click), 2 instructions and skill side by side: when each is read and who decides.
  diagram: window, instructions, preferences, sections: [5, floor up], tools, question: [2], every, description, became, free,
  compare { instructions { cap, when, who }, skill { cap, when, who } }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <SkillWindow tone="soft" />
    <SkillSections tone="soft" :style="{ opacity: clicks >= 1 ? 0 : 1, transform: clicks >= 1 ? 'translateX(60px)' : 'none', transition: 'opacity 0.6s, transform 0.6s' }" />
    <g :style="{ transform: clicks >= 1 ? 'translateY(134px)' : 'none', transition: 'transform 0.7s 0.3s' }">
      <DgSlab :x="60" :y="88" :w="166" :h="22" :label="t.tools" :size="14" tone="soft" />
      <DgSlab :x="60" :y="44" :w="166" :h="40" :label="t.question" :size="14" :lh="17" tone="soft" />
    </g>
    <path d="M256 44 h8 V328 h-8" vector-effect="non-scaling-stroke" class="dg-line" :class="clicks === 1 ? 'v' : 'g'" :style="{ transformBox: 'fill-box', transformOrigin: 'bottom', transform: clicks >= 1 ? 'scaleY(0.528)' : 'none', transition: 'transform 0.7s 0.3s, stroke 0.4s' }" />
    <text x="280" y="266" class="dg-b" style="font-size:17px" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">{{ t.every }}</text>
    <DgStep :at="1">
      <DgSlab :x="60" :y="248" :w="166" :h="22" :label="t.description" :size="14" :tone="clicks === 1 ? 'violet' : 'soft'" />
      <text x="280" y="288" class="dg-note">{{ t.became }}</text>
      <text x="143" y="110" text-anchor="middle" class="dg-note">{{ t.free }}</text>
    </DgStep>
    <DgStep :at="2">
      <path d="M584 96 V300" class="dg-line g" />
      <text x="604" y="120" class="dg-cap" style="fill:#080635">{{ t.compare.instructions.cap }}</text>
      <text x="604" y="148" class="dg-b" style="font-size:17px">{{ t.compare.instructions.when }}</text>
      <text x="604" y="170" class="dg-note">{{ t.compare.instructions.who }}</text>
      <text x="604" y="230" class="dg-cap dg-violet">{{ t.compare.skill.cap }}</text>
      <text x="604" y="258" class="dg-b dg-violet" style="font-size:17px">{{ t.compare.skill.when }}</text>
      <text x="604" y="280" class="dg-note">{{ t.compare.skill.who }}</text>
    </DgStep>
  </svg>
</template>
