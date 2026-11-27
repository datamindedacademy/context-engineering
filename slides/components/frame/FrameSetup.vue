<!-- Frame, "Workshop setup". The setup steps as numbered rows (the ix-rows form: a violet serif number, a bold step, a grey line under it); a step with commands shows them on the right, in monospace, in a pale box (the sm-raw colours, navy text), one command per line. HTML, not SVG. No clicks: the slide stays up while the room works.
  diagram: steps: [{ b (the step), s (one grey line, optional), code: [lines] (optional) }]. b and s may hold <code> for a name or a path. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <div style="margin-top: 4px">
    <div v-for="(st, i) in t.steps" :key="i" style="display: grid; grid-template-columns: 30px 1fr auto; gap: 16px; align-items: center; padding: 9px 0; border-bottom: 1px solid #e4e3ec">
      <b style="font-family: 'El Messiri', Georgia, serif; font-size: 24px; line-height: 1; color: #543edc">{{ i + 1 }}</b>
      <div style="min-width: 0">
        <div style="font-size: 19px; font-weight: 700; line-height: 1.3; color: #080635" v-html="st.b" />
        <div v-if="st.s" style="margin-top: 2px; font-size: 15px; line-height: 1.35; color: #8a88a3" v-html="st.s" />
      </div>
      <div v-if="st.code" style="background: #f5f5f8; border: 1px solid #e4e3ec; border-radius: 8px; padding: 7px 14px">
        <div v-for="(c, j) in st.code" :key="j" style="font-family: ui-monospace, Menlo, monospace; font-size: 13.5px; line-height: 1.6; color: #080635; white-space: nowrap">{{ c }}</div>
      </div>
    </div>
  </div>
</template>
