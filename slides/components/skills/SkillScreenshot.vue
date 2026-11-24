<!-- Skills, the evidence card of the Extras ("Why skills", "Progressive disclosure table"): a real screenshot of a published source, cropped to what the room must read, in a white card with a shadow; the page's citation line names the source. No clicks: the picture is there from the start.
  Props: src (the image under public/), size: [width, height] of the image in pixels, crop: [x, y, w, h] in image pixels (default: the whole image), width: the card's width on the slide (CSS, default '88%'), marks: [{ x, y, w }] violet underlines in image pixels (a line under the sentence to read; drawn from the start, not at a click).
  diagram: shot { alt }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const props = withDefaults(defineProps<{ src: string, size: [number, number], crop?: [number, number, number, number], width?: string, marks?: { x: number, y: number, w: number }[] }>(), { width: '88%', marks: () => [] })
const { t } = useDg()
const box = computed(() => props.crop ?? [0, 0, props.size[0], props.size[1]])
// the image is scaled so the crop fills the card; the card hides the rest
const img = computed(() => {
  const [x, y, w, h] = box.value
  return { width: `${(props.size[0] / w) * 100}%`, left: `${(-x / w) * 100}%`, top: `${(-y / h) * 100}%` }
})
</script>

<template>
  <figure style="margin: 18px auto 0" :style="{ width }">
    <div style="position: relative; overflow: hidden; background: #fff; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)"
      :style="{ aspectRatio: `${box[2]} / ${box[3]}` }">
      <img :src="src" :alt="t.shot?.alt" style="position: absolute; max-width: none; border: none; border-radius: 0; box-shadow: none" :style="img">
      <svg :viewBox="`${box[0]} ${box[1]} ${box[2]} ${box[3]}`" preserveAspectRatio="none" style="position: absolute; inset: 0; width: 100%; height: 100%">
        <rect v-for="(m, i) in marks" :key="i" :x="m.x" :y="m.y" :width="m.w" :height="box[3] / 60" rx="2" style="fill: #543edc" />
      </svg>
    </div>
  </figure>
</template>
