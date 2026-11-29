<script setup lang="ts">
// The agent loop in the shared diagram grammar, redrawn after Anthropic,
// "Building effective agents" (2024). The context window box shows what the
// harness sends to the model on every call. viewBox = rendered px.
withDefaults(defineProps<{ active?: 'window' | 'loop' | '' }>(), { active: '' })
</script>

<template>
  <svg viewBox="0 0 868 300" class="ce-loop" role="img" aria-label="Agent loop: you send a request to the model; the model calls tools and gets tool results; the model answers you. On every call, the harness sends the whole context window to the model.">
    <defs>
      <marker id="ce-loop-ah" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#080635" /></marker>
    </defs>
    <!-- boxes -->
    <g class="box"><rect x="4" y="40" width="150" height="52" rx="6" /><text x="79" y="73" text-anchor="middle">You</text></g>
    <g class="box" :class="{ on: active === 'loop' }"><rect x="359" y="40" width="150" height="52" rx="6" /><text x="434" y="73" text-anchor="middle">Model</text></g>
    <g class="box"><rect x="714" y="40" width="150" height="52" rx="6" /><text x="789" y="73" text-anchor="middle">Tools</text></g>
    <g class="box wide" :class="{ on: active === 'window' }"><rect x="259" y="210" width="350" height="52" rx="6" /><text x="434" y="243" text-anchor="middle">Context window</text></g>
    <!-- you ↔ model -->
    <line x1="154" y1="54" x2="355" y2="54" class="flow" marker-end="url(#ce-loop-ah)" />
    <text x="254" y="42" class="edge" text-anchor="middle">request</text>
    <line x1="359" y1="80" x2="158" y2="80" class="flow" marker-end="url(#ce-loop-ah)" />
    <text x="254" y="110" class="edge" text-anchor="middle">answer</text>
    <!-- model ↔ tools -->
    <line x1="509" y1="54" x2="710" y2="54" class="flow" marker-end="url(#ce-loop-ah)" />
    <text x="611" y="42" class="edge" text-anchor="middle">tool call</text>
    <line x1="714" y1="80" x2="513" y2="80" class="flow" marker-end="url(#ce-loop-ah)" />
    <text x="611" y="110" class="edge" text-anchor="middle">tool result</text>
    <!-- window → model -->
    <line x1="434" y1="210" x2="434" y2="96" class="flow" marker-end="url(#ce-loop-ah)" />
    <text x="446" y="160" class="edge">sent on every call</text>
    <text x="434" y="290" class="edge" text-anchor="middle">instructions, your request, every tool call and every tool result so far</text>
  </svg>
</template>

<style scoped>
.ce-loop { display: block; width: 100%; height: auto; }
.box rect { fill: #fff; stroke: var(--ce-ink); stroke-width: 2; }
.box text { font-size: 20px; font-weight: 600; fill: var(--ce-ink); }
.box.on rect { fill: var(--ce-accent); stroke: var(--ce-accent); }
.box.on text { fill: #fff; font-weight: 700; }
.flow { stroke: var(--ce-ink); stroke-width: 2; }
.edge { font-size: 18.4px; fill: var(--ce-muted); }
</style>
