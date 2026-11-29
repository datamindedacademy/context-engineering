---
layout: default
title: Choose how the agent reaches each system
label: 'Wrap-up'
class: sm
clicks: 4
---

# Choose how the agent reaches each system

<svg class="dg" viewBox="0 0 868 318" style="margin-top: 0.4rem">
  <g class="dg-slab-s"><rect x="25" y="0" width="150" height="30" rx="15"/><text x="100" y="20" text-anchor="middle" style="font-size:14px">a system to reach</text></g>
  <DgArrow d="M100 30 V53" tone="grey" />
  <g v-for="(q, i) in [['Per-user rights', 'on a shared agent?', 'remote MCP server', 'payments: own limit', 'v'], ['A good CLI, and', 'a shell to run it?', 'CLI + a skill', 'returns', 'n'], ['Shared, or used', 'in a chat app?', 'MCP server', 'shipping: 3 agents', 'v']]" :key="i" :style="{ opacity: $clicks >= i ? 1 : 0, transition: 'opacity 0.4s' }">
    <template v-if="i > 0">
      <DgArrow :d="`M${i * 240 - 50} 115 H${i * 240 + 8}`" tone="grey" />
      <text :x="i * 240 - 21" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">no</text>
    </template>
    <polygon :points="`${100 + i * 240},55 ${190 + i * 240},115 ${100 + i * 240},175 ${10 + i * 240},115`" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text :x="100 + i * 240" y="112" text-anchor="middle" class="dg-b" style="font-size:13px">{{ q[0] }}</text>
    <text :x="100 + i * 240" y="129" text-anchor="middle" class="dg-b" style="font-size:13px">{{ q[1] }}</text>
    <DgArrow :d="`M${100 + i * 240} 175 V218`" :tone="q[4] === 'v' ? 'violet' : 'navy'" />
    <text :x="110 + i * 240" y="200" class="dg-note" style="font-size:13px">yes</text>
    <g :class="q[4] === 'v' ? 'dg-slab-v' : 'dg-slab'"><rect :x="15 + i * 240" y="220" width="170" height="48" rx="8"/><text :x="100 + i * 240" y="250" text-anchor="middle" :class="q[4] === 'v' ? '' : 'dg-b'" style="font-size:17px">{{ q[2] }}</text></g>
    <text :x="100 + i * 240" y="296" text-anchor="middle" class="dg-note" style="font-size:13px">{{ q[3] }}</text>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <DgArrow d="M670 115 H712" tone="grey" />
    <text x="691" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">no</text>
    <g class="dg-slab"><rect x="714" y="80" width="150" height="70" rx="8"/></g>
    <text x="789" y="108" text-anchor="middle" class="dg-b" style="font-size:16px">a plain tool</text>
    <text x="789" y="128" text-anchor="middle" class="dg-note" style="font-size:12px">a function in the</text>
    <text x="789" y="143" text-anchor="middle" class="dg-note" style="font-size:12px">agent’s own code</text>
  </g>
</svg>
<div v-click="4" style="display: flex; align-items: center; gap: 12px; margin-top: 0.8rem; flex-wrap: wrap">
  <span class="sm-cap">A server costs</span>
  <span class="sm-chip">all its tools in the window</span>
  <span class="sm-chip">a process to run</span>
  <span class="sm-chip">code and content you trust</span>
</div>

<style>
.sm-chip { font-size: 15px; color: #080635; background: #eeedf3; border-radius: 999px; padding: 5px 14px; }
</style>

<!--
DRAFT: Mario to align this rule with Ege before it is taught. The starting point is Ege and Jan's rule from the skills-and-MCP client workshop: prefer an established CLI when the agent has a shell; choose MCP when the server can do what the CLI can't, when there is no shell, or when MCP is the approved access route.

~3 min. All four technologies are in now, so one question the MCP chapter left open: how should the agent reach a system? Ask it per system, not per agent: the same support agent uses an MCP server for payments and a CLI for returns. Three questions, in this order; the first yes decides.

Per-user rights on a shared agent? Many people use one hosted agent (the support team's chat assistant), and each has their own refund limit. A CLI on that agent holds one login for everyone, even a CLI with a proper OAuth sign-in such as gh. A remote MCP server lets the host sign in each user, so the agent acts with that person's rights. On your own laptop this question is a no: your CLI already acts as you.

[click] A good CLI, and a shell to run it? Then use the CLI, and pair it with a skill that says how to use it well: the commands that matter, the flags, the order. Cheap up front, and the agent can filter the output before it reads it. Returns: one agent, it has a shell, and the returns team ships a CLI.

[click] Shared, or used in a chat app? No good CLI, so something has to be built. If other agents or apps use the tool, build it once as an MCP server, maintained by the team that knows the system, and every MCP host can use it: the twelve tools against four servers from the MCP chapter. A chat app such as Claude.ai or ChatGPT has no shell and no code of yours; a server is the way in. Shipping: three agents use it. A company may also make MCP the approved route; then that decides.

[click] No to all three: one agent, a tool only it uses. Write a plain tool, a function in the agent's own code. A protocol between your agent and a server only it uses adds a process and gains nothing. And if no model decides when to call it (a nightly job always pulls the day's stuck parcels), that is ordinary code: call the API directly.

[click] What you take on with every server you connect: all its tools in the window, a process to run or someone else's that can go down, and code and content you trust.

A practical order, from several guides: start with a function or a CLI, and turn it into a server when a second agent or app needs it.
https://buildwithfern.com/post/mcp-vs-cli-api-access
https://evilmartians.com/chronicles/most-mcp-servers-dont-need-to-exist-your-case-might-be-an-exception

Ask the room: which of your current integrations would still need to be an MCP server by these questions?
-->
