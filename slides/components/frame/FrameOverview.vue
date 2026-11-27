<!-- Frame, "Course overview" (the first slide of parts/01-introduction.md, which is also the Introduction's chapter divider). The two days as the vertical timeline of the course opening (co-timeline in styles/chapters.css, slide class `ce`): the day label on the left, the chapters on one navy line with a dot each. The four technologies are bold ink; the frame chapters (Introduction, Recap, Conclusions) are muted with a hollow dot.
  The chapter marked `start` is where the course begins now: violet text, a violet dot, and a violet pill after its name. No clicks.
  diagram: days: [{ day, items: [{ name, frame?: true, start?: true }] }], start (the pill's words). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <div class="ce-visual fr-overview">
    <div class="co-timeline">
      <div v-for="(d, i) in t.days" :key="i" class="co-day">
        <span>{{ d.day }}</span>
        <ol>
          <li v-for="(it, j) in d.items" :key="j" :class="{ 'co-frame': it.frame, 'fr-start': it.start }">
            {{ it.name }}<span v-if="it.start" class="fr-pill">{{ t.start }}</span>
          </li>
        </ol>
      </div>
    </div>
  </div>
</template>

<style>
/* seven chapters: a little tighter than the opening's six, so the timeline stays clear of the title rule */
.slidev-page .slidev-layout.ce .fr-overview .co-timeline { gap: 18px; }
.slidev-page .slidev-layout.ce .fr-overview .co-timeline .co-day li { padding-top: 3px; padding-bottom: 3px; }
.slidev-page .slidev-layout.ce .co-timeline .co-day li.fr-start { color: var(--ce-accent); font-weight: 600; }
.slidev-page .slidev-layout.ce .co-timeline .co-day li.fr-start::before { background: var(--ce-accent); border: 2px solid var(--ce-accent); box-shadow: 0 0 0 4px #ece9fc; }
.slidev-page .slidev-layout.ce .co-timeline .co-day li .fr-pill {
  display: inline-block; margin-left: 16px; padding: 2px 12px; vertical-align: 3px;
  border: 1.5px solid var(--ce-accent); border-radius: 999px;
  font-size: 13px; font-weight: 700; letter-spacing: 0.12em; line-height: 1.5; text-transform: uppercase; color: var(--ce-accent);
}
</style>
