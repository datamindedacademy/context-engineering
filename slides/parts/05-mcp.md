---
layout: section
class: course-divider
title: "MCP"
---

<p class="section-index">Day 1</p>

# MCP

<!--
Owner: Mario. Duration: 2h: 45 min theory (about 36.5 min of slides, the rest for questions), 75 min exercise (exercises/2-mcp/README.md).

The flow, the same for every chapter:
1. The problem (~5.5 min): the support agent knows the store's rules but can't see the delivery date, so it refuses a refund the customer is owed. A hand-written tool fixes it, until a second agent needs the same tool and a second system (Stripe, for the refund) needs one in every agent: agents × systems. MCP is the shared protocol, with its own slide: one open standard, and ready-made servers from Stripe and Shopify.
2. How MCP works (~7.5 min): to the model, an MCP tool is just a tool. Host, client, server. Resources and prompts, briefly. Building a server is easy: ten lines of Python.
3. Design tools for the model (~15 min): two requests do the work, list and call, so every tool enters the window twice. Connecting every server fills the window (tool bloat), so load definitions when the task needs them. Design tools around tasks, not endpoints, write each of a tool's five parts for the model, and test them on real tickets.
4. MCP or not (~7.5 min): what a CLI is; three questions decide whether a tool needs a server; the repaired support agent.
5. One summary slide.

Takeaway: MCP changes where an agent's tools come from, not what they cost. Use a server when a tool is shared, and design every tool to cost little context.

Running example, continued from RAG: the store's customer support agent. It has the tool that reads the customer's orders, the case notes from the Introduction, and the search over the policies and past cases from RAG. The ticket, sent on 18 March: "My headphones from order 4417 arrived broken. I'd like my money back." In this chapter the agent reaches the store's four systems: orders (Shopify), payments (Stripe), and the in-house shipping and returns systems. The two products are real and publish their own MCP servers; the in-house systems are where the store writes its own.
- Problem: the policy search finds the rule (broken on arrival: full refund within 30 days of delivery), but the delivery date is in shipping. The agent counts from the order date and refuses a refund the customer is owed. A shipping tool fixes it; then the team's ChatGPT needs the same tool, and the refund needs a Stripe tool in every agent, until three agents and four systems need twelve tools. Later in the chapter, four systems' tool lists fill the window before the ticket arrives.
- Method: MCP in general (Part 1), then how to design tools that cost little (Part 2), then when MCP is the right interface (Part 3).
- Repair: each system as an MCP server or a CLI, with few tools and small tool results, loaded on search (end of Part 3).
- Still wrong at the end: the agent can do everything, and does it its own way. It skips checks, and each reply has a different form. The Skills chapter starts there.
Security is left out on purpose: it gets its own course. It appears once, as one of the costs of a server.
-->

---
layout: default
title: The agent can't reach the systems it needs
label: 'MCP'
class: sm
clicks: 3
---

# The agent can't reach the systems it needs

<p class="sm-ask" style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.4rem; font-size: 21px"><span>“My headphones from order 4417 arrived broken. I'd like my money back.”</span><span class="ix-pill" style="font-family: 'DM Sans', sans-serif">what if</span></p>
<div class="sm-tag sm-coral" style="margin-top: 0.8rem; padding: 10px 18px">
  <div class="sm-cap" style="font-size: 12px">Agent</div>
  <div style="font-size: 19px; color: #080635; margin-top: 2px">“Broken items are refunded within 30 days. Your order is 34 days old, so I can't refund it.”</div>
</div>
<svg class="dg" viewBox="0 0 868 168" style="margin-top: 0.7rem">
  <text x="440" y="20" text-anchor="middle" class="dg-b" style="font-size:15px;fill:#c2412a">34 days since the order: refused</text>
  <path d="M90 40 V30 H790 V40" style="fill:none;stroke:#fc6b51;stroke-width:2"/>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="635" y="64" text-anchor="middle" class="dg-b dg-violet" style="font-size:15px">15 days since delivery: refund owed</text>
    <path d="M481 84 V74 H790 V84" style="fill:none;stroke:#543edc;stroke-width:2"/>
  </g>
  <path d="M60 106 H820" class="dg-line g"/>
  <circle cx="90" cy="106" r="7" style="fill:#080635"/>
  <circle cx="790" cy="106" r="7" style="fill:#080635"/>
  <text x="90" y="136" text-anchor="middle" class="dg-b" style="font-size:16px">12 Feb · ordered</text>
  <text x="90" y="156" text-anchor="middle" class="dg-note">in orders: the agent sees it</text>
  <text x="790" y="136" text-anchor="middle" class="dg-b" style="font-size:16px">18 Mar</text>
  <text x="790" y="156" text-anchor="middle" class="dg-note">ticket</text>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }">
    <circle cx="481" cy="106" r="7" style="fill:#543edc"/>
    <text x="481" y="136" text-anchor="middle" class="dg-b dg-violet" style="font-size:16px">3 Mar · delivered</text>
    <text x="481" y="156" text-anchor="middle" class="dg-note">in shipping: the agent can't see it</text>
  </g>
</svg>
<div v-click="2" style="display: grid; grid-template-columns: auto 1fr 1fr; gap: 16px; align-items: center; margin-top: 0.6rem">
  <span class="sm-cap" style="white-space: nowrap">It has no connection to</span>
  <div v-for="(t, k) in [['shipping', 'read the delivery date'], ['Stripe', 'refund the 89 euro']]" :key="t[0]" class="sm-tag sm-plain" style="display: flex; align-items: center; gap: 10px; padding: 8px 16px; white-space: nowrap" :style="{ opacity: $clicks >= 2 + k ? 1 : 0, transition: 'opacity 0.4s' }">
    <svg width="16" height="16" viewBox="0 0 18 18" style="flex: none"><path d="M4 4 L14 14 M14 4 L4 14" style="fill:none;stroke:#fc6b51;stroke-width:2.4;stroke-linecap:round"/></svg>
    <b style="font-size: 18px; color: #080635">{{ t[0] }}</b>
    <span style="margin: 0 0 0 auto; font-size: 16px; color: #686276">{{ t[1] }}</span>
  </div>
</div>
<!--
~2 min. Back to the support agent, with a new ticket. The customer writes on 18 March: the headphones from order 4417 arrived broken, and they want their money back.

Read the agent's reply first. It sounds reasonable: it found the rule (since the RAG chapter it searches the policies), it looked up the order with the orders tool we wrote by hand in the Introduction (headphones, 89 euro, ordered on 12 February), and it counted. 34 days, past the 30, no refund. Ask the room what is wrong before you click.

[click] The rule is a full refund within 30 days of delivery, not of the order. The headphones were on backorder and were delivered on 3 March: 15 days ago, well inside the 30 days. The customer is owed a refund. Why does the agent know one date and not the other? They live in different systems. The order record, in Shopify, is written when the customer pays: items, price, order date. Delivery happens weeks later at the carrier, and this store tracks it in its own shipping system. The agent has a tool for orders and none for shipping, so it counted from the only date it had. Right rule, wrong case. The coral is the failure to remember: a refund the customer is owed, refused with the right rule.

[click] So the agent isn't missing knowledge, it's missing a connection: to answer, it needs to read the delivery date from shipping.

[click] And to settle the ticket, not only answer it, it needs a second one: refund the 89 euro. Refunds go through Stripe, the store's payment provider.

This is not a RAG problem. RAG gave the agent documents that rarely change, indexed ahead of time. A delivery date is a live record, one per order, in a system the store runs; a refund is an action. Neither can be put in the context beforehand. Remember the limits of the model from the Introduction: it is frozen in time and can't act. The only way in is a tool that calls the system when the ticket arrives. How agents get those connections is what this chapter is about.

Bridge: the fix looks easy. Give the agent a tool for shipping.
-->

---
layout: default
title: Every agent needs glue code for every system
label: 'MCP'
class: sm
clicks: 3
---

# Every agent needs glue code for every system

<svg class="dg" viewBox="0 0 868 314">
  <g v-for="s in [['orders', 'Shopify', 42, 0], ['shipping', 'in-house', 114, 0], ['payments', 'Stripe', 186, 2], ['returns', 'in-house', 258, 3]]" :key="'l' + s[0]">
    <path v-for="(a, i) in [[60, 0], [152, 1], [244, 3]]" :key="i" :d="`M366 ${a[0]} L700 ${s[2]}`" class="dg-line g" style="stroke-width:1.5" :style="{ opacity: Math.max(a[1], s[3]) <= $clicks ? 1 : 0, transition: 'opacity 0.5s' }"/>
  </g>
  <g v-for="(a, i) in [['support agent', 'Python function', 0], ['ChatGPT', 'GPT action', 1], ['Claude Code', 'plugin', 3]]" :key="a[0]" :style="{ opacity: a[2] <= $clicks ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect x="0" :y="20 + i * 92" width="366" height="80" rx="10" style="fill:#f3f3f7"/>
    <IxGlyph kind="agent" :x="26" :y="42 + i * 92" :s="1" />
    <text x="46" :y="48 + i * 92" class="dg-b" style="font-size:16px">{{ a[0] }}</text>
    <text x="350" :y="48 + i * 92" text-anchor="end" class="dg-note">{{ a[1] }}</text>
    <g v-for="(s, k) in [['orders', 0], ['shipping', 0], ['payments', 2], ['returns', 3]]" :key="s[0]" :style="{ opacity: Math.max(a[2], s[1]) <= $clicks ? 1 : 0, transition: 'opacity 0.4s' }">
      <rect :x="46 + k * 78" :y="64 + i * 92" width="74" height="24" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.2"/>
      <text :x="83 + k * 78" :y="81 + i * 92" text-anchor="middle" style="font-size:13px;fill:#4a4560">{{ s[0] }}</text>
    </g>
  </g>
  <g v-for="s in [['orders', 'Shopify', 42, 0], ['shipping', 'in-house', 114, 0], ['payments', 'Stripe', 186, 2], ['returns', 'in-house', 258, 3]]" :key="s[0]" class="dg-slab" :style="{ opacity: s[3] <= $clicks ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect x="700" :y="s[2] - 22" width="160" height="44" rx="8"/>
    <text x="780" :y="s[2] - 3" text-anchor="middle" class="dg-b" style="font-size:15px">{{ s[0] }}</text>
    <text x="780" :y="s[2] + 15" text-anchor="middle" style="font-size:13px;fill:#686276">{{ s[1] }}</text>
  </g>
  <text x="533" y="308" text-anchor="middle" class="dg-b" :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">3 × 4 = 12 tools to write and keep working</text>
</svg>
<div style="margin-top: 0.7rem; min-height: 64px">
  <div class="ix-cap">{{ ['ONE AGENT, A SECOND TOOL', 'A SECOND AGENT', 'A THIRD SYSTEM', 'EVERY AGENT × EVERY SYSTEM'][$clicks] }}</div>
  <div class="ix-line" style="font-size: 19px">{{ ['Next to orders, a shipping tool fixes the ticket: 15 days, refund owed.', 'The team’s ChatGPT needs both too. Write each tool again, its way.', 'Refunds go through Stripe: one more tool, in every agent.', 'Each copy breaks when its system’s API changes. This doesn’t scale.'][$clicks] }}</div>
</div>

<!--
~2 min. The fix for the ticket looks easy, so let's build it and watch what it costs.

The support agent already has one tool, the orders tool from the Introduction. It gets a second one for the shipping system: a function in our agent's code that calls the shipping API and returns the delivery date. The agent sees 3 March, counts 15 days, and the ticket is solved. One agent, two systems, two tools. Fine.

[click] Then the support team asks for the same thing in ChatGPT, where they spend their day. The functions we wrote don't help there: ChatGPT adds tools its own way (an action, described with an OpenAPI spec, served from a URL we host). Same two tools, written again, in another format. Every agent product has its own way to add a tool.

[click] Now we want the agent to settle the ticket, not only answer it: refund the 89 euro. Refunds go through Stripe, the store's payment provider. That is one more tool, and again one per agent: six tools for two agents and three systems.

[click] The developers want the same in Claude Code, and the agents also need the returns system. Three agents and four systems: twelve tools, each in its agent's format, each written by whoever builds that agent. When a system changes its API, every copy breaks. Every team building an agent repeats the work, and it grows with agents × systems.

Bridge: what if every agent and every system agreed on one way to talk?
-->

---
layout: default
title: MCP connects any agent to any system, once
label: 'MCP'
class: sm
clicks: 1
---

# MCP connects any agent to any system, once

<svg class="dg" viewBox="0 0 868 222">
  <path v-for="(y, i) in [36, 110, 184]" :key="'a' + y" :d="`M366 ${y} H520`" class="dg-line v" style="transform-box: fill-box; transform-origin: left center" v-motion :initial="{ scaleX: 0 }" :enter="{ scaleX: 1, transition: { delay: 750 + i * 90, duration: 350 } }"/>
  <path v-for="(y, j) in [28, 84, 140, 196]" :key="'s' + y" :d="`M560 ${y} H700`" class="dg-line v" style="transform-box: fill-box; transform-origin: left center" v-motion :initial="{ scaleX: 0 }" :enter="{ scaleX: 1, transition: { delay: 1050 + j * 90, duration: 350 } }"/>
  <g style="transform-box: fill-box; transform-origin: center" v-motion :initial="{ scaleY: 0 }" :enter="{ scaleY: 1, transition: { delay: 450, duration: 350 } }">
    <rect x="520" y="6" width="40" height="212" rx="10" style="fill:#543edc"/>
    <text x="540" y="117" text-anchor="middle" transform="rotate(-90 540 112)" style="fill:#fff;font-weight:700;letter-spacing:3px">MCP</text>
  </g>
  <g v-for="(a, i) in ['support agent', 'ChatGPT', 'Claude Code']" :key="a" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: i * 80, duration: 400 } }">
    <rect x="0" :y="6 + i * 74" width="366" height="60" rx="10" style="fill:#f3f3f7"/>
    <IxGlyph kind="agent" :x="26" :y="36 + i * 74" :s="1" />
    <text x="46" :y="42 + i * 74" class="dg-b" style="font-size:16px">{{ a }}</text>
    <rect x="228" :y="23 + i * 74" width="122" height="26" rx="5" style="fill:#543edc"/>
    <text x="289" :y="41 + i * 74" text-anchor="middle" style="font-size:13px;fill:#fff;font-weight:700">speaks MCP</text>
  </g>
  <g v-for="(s, j) in [['orders', 'Shopify'], ['shipping', 'in-house'], ['payments', 'Stripe'], ['returns', 'in-house']]" :key="s[0]" v-motion :initial="{ x: 40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 150 + j * 80, duration: 400 } }">
    <g :class="$clicks >= 1 && s[1] !== 'in-house' ? 'dg-slab-v' : 'dg-slab'">
      <rect x="700" :y="6 + j * 56" width="160" height="44" rx="8" style="transition: fill 0.4s, stroke 0.4s"/>
      <text x="780" :y="25 + j * 56" text-anchor="middle" class="dg-b" style="font-size:15px">{{ s[0] }}</text>
      <text x="780" :y="43 + j * 56" text-anchor="middle" style="font-size:13px" :style="{ fill: $clicks >= 1 && s[1] !== 'in-house' ? '#543edc' : '#686276' }">{{ s[1] }}</text>
    </g>
  </g>
</svg>
<div style="margin-top: 0.8rem">
  <div class="ix-cap">MCP · MODEL CONTEXT PROTOCOL</div>
  <div class="ix-line" style="font-size: 20px">One open standard for connecting agents to tools and data.</div>
  <div style="font-size: 15px; color: #686276; margin-top: 4px">Open since November 2024 · Linux Foundation · Claude, ChatGPT, Gemini, Copilot, Cursor, VS Code</div>
</div>
<p v-click="1" class="sm-say" style="margin-top: 0.7rem; font-size: 21px">Stripe and Shopify already publish a server. You connect it.</p>

<!--
~1.5 min. That way exists: MCP, the Model Context Protocol. One open standard between agents and the systems they use.

The agent side is mostly done for you. Claude, ChatGPT, Cursor and most agent products ship with MCP support built in. For your own agent, the SDK or framework brings it: the Claude Agent SDK, the OpenAI Agents SDK and LangChain's MCP adapters all connect to MCP servers. Nobody writes per-system glue code inside the agent any more.

What is left is one server per system: a small program that wraps the system's API and describes its tools in the standard way. Any agent that speaks MCP can then use any server. Twelve tools in three formats become four servers, and a fifth agent costs nothing on the system side. People compare it to USB-C: one plug, any device.

It is an open standard, not one vendor's feature. Anthropic published it in November 2024. In December 2025 it was donated to the Agentic AI Foundation under the Linux Foundation, co-founded with OpenAI and Block. Claude, ChatGPT, Gemini, Copilot, Cursor and VS Code all support it.

[click] And because it is a standard, the server is built by whoever knows the system best, once, for everyone. Stripe runs an official remote MCP server at mcp.stripe.com, with tools for customers, payments and refunds, and a sign-in per user. Shopify publishes MCP servers for a store's catalog, cart and customer orders. The refund tool we were about to write in every agent already exists. The in-house systems, shipping and returns, have no vendor: the store writes those servers itself, once (Part 1 builds the shipping one).

How a server and an agent talk is Part 1; what that costs the agent is Part 2.

Sources:
- https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation (9 Dec 2025)
- https://modelcontextprotocol.io/docs/learn/architecture
- https://docs.stripe.com/mcp
- https://shopify.dev/docs/apps/build/storefront-mcp
The agents × systems vs agents + systems picture is a common way to explain MCP; the Agentic AI Foundations course (Stefan) uses it too.

Bridge: so what does an agent actually get from MCP? Less than people think.
-->

---
layout: section
class: course-divider
title: "MCP · How MCP works"
---

<p class="section-index">MCP · Part 1 of 3</p>

# How MCP works

<!--
Part 1 of 3, about 7.5 min: what MCP changes for the model (nothing), the three roles, what a server can offer, and how little code a server takes.

What to remember from this part: MCP changes where tools come from, not what the model sees. Writing a server is the easy part; write its name, description, inputs, result and errors for the model.
-->

---
layout: default
title: To the model, an MCP tool is just a tool
label: 'How MCP works'
class: sm
clicks: 2
---

# To the model, an MCP tool is just a tool

<svg class="dg" viewBox="0 0 868 256">
  <text x="10" y="22" class="dg-cap">TOOLS WRITTEN INTO THE HARNESS</text>
  <IxGlyph kind="agent" :x="50" :y="150" :s="2" />
  <text x="50" y="198" text-anchor="middle" class="dg-b">model</text>
  <DgArrow d="M82 138 H178" />
  <text x="130" y="126" text-anchor="middle" class="dg-note">call</text>
  <DgArrow d="M178 164 H82" />
  <text x="130" y="186" text-anchor="middle" class="dg-note">result</text>
  <rect x="188" y="56" width="212" height="188" rx="14" class="dg-frame"/>
  <text x="188" y="46" class="dg-cap" style="fill:#080635">HARNESS</text>
  <DgSlab :x="206" :y="80" :w="176" :h="40" :rx="8" label="read_orders" />
  <DgSlab :x="206" :y="132" :w="176" :h="40" :rx="8" label="search_policies" />
  <text x="294" y="214" text-anchor="middle" class="dg-note">code inside the agent</text>
  <g v-click="1">
    <path d="M434 10 V246" class="dg-line g dash"/>
    <text x="458" y="22" class="dg-cap dg-violet">TOOLS FROM MCP SERVERS</text>
    <IxGlyph kind="agent" :x="490" :y="150" :s="2" />
    <text x="490" y="198" text-anchor="middle" class="dg-b">model</text>
    <DgArrow d="M522 138 H586" />
    <text x="554" y="126" text-anchor="middle" class="dg-note">call</text>
    <DgArrow d="M586 164 H522" />
    <text x="554" y="186" text-anchor="middle" class="dg-note">result</text>
    <rect x="596" y="56" width="156" height="188" rx="14" class="dg-frame"/>
    <text x="596" y="46" class="dg-cap" style="fill:#080635">HARNESS</text>
    <text x="820" y="46" text-anchor="middle" class="dg-cap">SERVERS</text>
    <g v-for="(t, i) in [['read_orders', 'orders'], ['shipment', 'shipping'], ['refund', 'payments']]" :key="t[0]">
      <DgSlab :x="610" :y="74 + i * 54" :w="128" :h="40" :rx="8" :label="t[0]" tone="soft" />
      <path :d="`M738 ${94 + i * 54} H776`" class="dg-line v dash"/>
      <DgSlab :x="776" :y="74 + i * 54" :w="88" :h="40" :rx="8" :label="t[1]" />
    </g>
  </g>
</svg>

<p v-click="2" class="sm-say" style="margin-top: 0.8rem">Judge an MCP server like any tool: by its tool list and its results.</p>

<!--
~2 min. Before we look inside MCP, the most useful thing to know about it: the model can't tell the difference.

Left: what the support agent has today, the agent loop from the Introduction. The model sees a list of tools, asks for a call, the harness runs it and puts the result in the window. The orders tool and the policy search are code inside our agent. That is how tools worked before MCP: in 2023 models learned to call functions, but every framework and every app defined those functions in its own code, in its own format.

[click] Right: the same loop with MCP. The orders tool, the shipment lookup and the refund now live in servers outside the agent, often run by the team that owns the system. The harness asks each server for its tools and forwards each call to the right server. The model still sees a tool list and still asks for a call.

[click] So the model sees exactly the same thing: a name, a description and the inputs of each tool. MCP changes where the tool list comes from and who maintains the tools. It does not make the model better at using them, and it does not make them cheaper.

The tip: judge an MCP server like any tool you would write yourself: how many tools it adds to the tool list, how well each says what it does and when to use it, and how big its results are. Everything from the Introduction about tools still holds.

Bridge: now one level deeper: who talks to whom.
-->

---
layout: default
title: One connection per server, remote or local
label: 'How MCP works'
class: sm
clicks: 3
---

# One connection per server, remote or local

<svg class="dg" viewBox="0 0 868 272" style="width: 90%; display: block; margin: 0 auto">
  <rect x="2" y="34" width="336" height="226" rx="16" class="dg-frame"/>
  <text x="2" y="20" class="dg-cap" style="fill:#080635">HOST</text>
  <text x="52" y="20" class="dg-note">the support agent</text>
  <IxGlyph kind="agent" :x="74" :y="140" :s="2.2" />
  <text x="74" y="194" text-anchor="middle" class="dg-b">agent loop</text>
  <g v-click="1">
    <g v-for="(c, i) in [80, 147, 214]" :key="c">
      <path :d="`M106 140 C 150 140, 150 ${c}, 186 ${c}`" class="dg-line g"/>
      <g class="dg-slab"><rect x="188" :y="c - 20" width="122" height="40" rx="8"/><text x="249" :y="c + 5" text-anchor="middle">client</text></g>
    </g>
  </g>
  <g v-click="2">
    <g v-for="(c, i) in [80, 147, 214]" :key="c">
      <DgArrow :d="`M312 ${c} H494`" tone="violet" />
      <g class="dg-slab"><rect x="500" :y="c - 22" width="164" height="44" rx="8"/><text x="582" :y="c + 5" text-anchor="middle">{{ ['orders server', 'payments server', 'shipping server'][i] }}</text></g>
      <path :d="`M666 ${c} H722`" class="dg-line g dash"/>
      <g class="dg-slab-s"><rect x="724" :y="c - 22" width="140" height="44" rx="8"/><text x="794" :y="c + 5" text-anchor="middle">{{ ['orders API', 'payments API', 'shipping API'][i] }}</text></g>
    </g>
  </g>
  <g v-click="3">
    <text v-for="(t, i) in ['remote', 'remote', 'local']" :key="i" x="419" :y="[80, 147, 214][i] - 9" text-anchor="middle" class="dg-b dg-violet" style="font-size:14px">{{ t }}</text>
  </g>
</svg>
<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; margin-top: 1rem">
  <div><div class="ix-cap">HOST</div><div style="font-size: 18px; color: #080635; margin-top: 4px">the app that runs the harness</div></div>
  <div v-click="1"><div class="ix-cap">CLIENT</div><div style="font-size: 18px; color: #080635; margin-top: 4px">inside the host, one per server</div></div>
  <div v-click="2"><div class="ix-cap">SERVER</div><div style="font-size: 18px; color: #080635; margin-top: 4px">offers one system's tools</div></div>
</div>
<p v-click="3" class="sm-say" style="margin-top: 0.9rem; font-size: 21px">Use the system owner's remote server if it exists. Run yours locally until others need it.</p>

<!--
~2 min. The three roles in MCP.

The host is the application that contains the harness from the last slide. Your own agent, Claude Code, ChatGPT, an IDE. Here it is the support agent. Why not call it the harness? Host is MCP's own word, the one you will read in the spec and the docs. For our own agent the host and the harness are the same program; in Claude Code or ChatGPT the host is the whole app, and the harness is the loop inside it.

[click] For every server it connects to, the host creates one client. "Client" is a confusing word here: it is not a separate program, it is the piece inside the host that holds the connection to one server. So one client per server and one connection per server mean the same thing.

[click] The server wraps one system and offers what it can do. Behind the server sits the system's normal API, with its normal access control. MCP standardises the agent-to-server side; the system itself doesn't need to know about MCP.

[click] Two ways to connect, and this is the part that matters for design. That is the tip at the bottom. Remote, over HTTP: the server runs somewhere else, often run by the team that owns the system, or by an outside provider such as a payment provider. You install nothing and they keep it up to date. A remote server can make the user sign in with their own account (OAuth), so the agent can do only what that account may do: the support agent's payments account refunds up to 100 euro per ticket. GitHub, Atlassian, Databricks and Google all run remote servers. Local, over standard input and output (stdio): the server is a process the host starts on the same machine. Typical for your own servers and for tools that need local files. The shipping server is ours; we build it in two slides.

The messages are JSON-RPC. Since the spec version of 28 July 2026, MCP is stateless: no handshake or session to keep open. Many tutorials from 2025 still describe the old handshake and features such as sampling and roots, which are now deprecated.

Sources: https://modelcontextprotocol.io/docs/learn/architecture ; changelog https://modelcontextprotocol.io/specification/2026-07-28/changelog
Idea from the skills-and-MCP client workshop, "MCP architecture" (Ege, Jan).

Bridge: and what does a server offer over that connection?
-->

---
layout: default
title: Beyond tools, resources and prompts
label: 'How MCP works'
class: sm
clicks: 2
---

# Beyond tools: resources and prompts

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin-top: 2.4rem">
  <div>
    <div class="sm-tag" style="padding: 18px 22px">
      <b style="font-family: 'El Messiri', Georgia, serif; font-size: 26px; margin-bottom: 8px">Tools</b>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>What</i><span>actions the model calls</span></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Example</i><code style="width: fit-content">shipment(order_id)</code></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Picked by</i><span>the model</span></div>
    </div>
  </div>
  <div v-click="1"><div>
    <div class="sm-tag" style="padding: 18px 22px">
      <b style="font-family: 'El Messiri', Georgia, serif; font-size: 26px; margin-bottom: 8px">Resources</b>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>What</i><span>data the app attaches</span></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Example</i><code style="width: fit-content">delays://carriers/today</code></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Picked by</i><span>the app or the user</span></div>
    </div>
  </div></div>
  <div v-click="2">
    <div class="sm-tag" style="padding: 18px 22px">
      <b style="font-family: 'El Messiri', Georgia, serif; font-size: 26px; margin-bottom: 8px">Prompts</b>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>What</i><span>templates the user starts</span></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Example</i><code style="width: fit-content">/delay-notice</code></div>
      <div class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>Picked by</i><span>the user</span></div>
    </div>
  </div>
</div>

<!--
~1 min. Tools are what most servers offer and what the rest of this chapter is about. A server can offer two more things. The difference is who decides that they enter the window.

Tools: the model decides to call them, as on the last slide.

[click] Resources: data the application or the user attaches, such as today's list of carrier delays by region. The model doesn't ask for them; the app or the user picks them, so they enter the window only when someone chooses.

[click] Prompts: reusable templates the user starts, such as a /delay-notice command the shipping server ships: "draft a notice for every customer whose parcel is stuck in a delayed region". In most hosts they show up as slash commands.

The spec has more (a server can ask the user to confirm in the middle of a call, and extensions such as small interactive UIs). We don't need them today.

Spec: https://modelcontextprotocol.io/specification/latest

Bridge: tools are what we need for the ticket. Let's build one.
-->

---
layout: default
title: Building a server is the easy part
label: 'How MCP works'
class: sm
---

# Building a server is the easy part

<div style="display: grid; grid-template-columns: 1.3fr 1fr; gap: 28px; align-items: start">
<div style="min-width: 0">
<div class="sm-code sm-sm">

```python {all|1-4|6-7|8-9|10|12-13}
from mcp.server import MCPServer
from our_store import shipping

mcp = MCPServer("shipping")

@mcp.tool()
def shipment(order_id: str) -> str:
    """Where a parcel is, or when it arrived.
    Use it before you answer about a delivery."""
    return shipping.status(order_id).one_line()

if __name__ == "__main__":
    mcp.run()
```

</div>
<div style="font-size: 17px; color: #4a4560; margin-top: 10px">
  <p v-click="4" style="margin: 0">The model never sees the code, only what it returns.</p>
  <p v-click="5" style="margin: 4px 0 0">A host on this machine can now start it.</p>
</div>
</div>
<div v-click="2" class="sm-tag" style="padding: 14px 20px; min-width: 0">
  <div class="ix-cap" style="margin-bottom: 6px">WHAT THE MODEL SEES</div>
  <div class="sm-kv"><i>name</i><code style="width: fit-content">shipment</code></div>
  <div class="sm-kv"><i>inputs</i><code style="width: fit-content">order_id: string, required</code></div>
  <div v-click="3" class="sm-kv" style="grid-template-columns: 1fr; gap: 3px"><i>description</i><span>Where a parcel is, or when it arrived. Use it before you answer about a delivery.</span></div>
  <div v-click="4" class="sm-kv"><i>result</i><code style="width: fit-content; white-space: normal">Order 4417: delivered 3 March</code></div>
</div>
</div>

<!--
~2.5 min. The shipping server from the roles slide: the local one, ours. Building it is the easy part. This is the official Python SDK, version 2; every major language has one.

[click] Import the SDK and our own client for the shipping system, then create the server and give it a name.
[click] A tool is a normal Python function with a decorator. Right: what the model sees. The function name becomes the tool name, the type hints become the inputs.
[click] The docstring becomes the description. That description is the only thing the model reads to decide whether and how to use the tool, so it says what the tool does and when to use it. Same rule as in the Introduction: the agent can only choose what it can tell apart.
[click] The body calls the shipping system's own API and returns one line ("Order 4417: delivered 3 March, left at the door"), not the system's full response. Access control stays where it was. The model never sees the code: it sees the name, the inputs and the description up front, and the result each time the tool runs. Right: the result joins what the model sees.
[click] Run it. By default it talks over standard input and output, so a host on the same machine starts it as a local process: our agent, an IDE. To share it with agents elsewhere, the same code can run over HTTP as a remote server (we do that in Part 3). Each host has its own way to register a server (a config file or a command). To test a server without an agent, use the MCP Inspector: npx @modelcontextprotocol/inspector.

Version note: in SDK v1 this class was called FastMCP (from mcp.server.fastmcp import FastMCP). Most tutorials still show that. Since v2.0.0 (July 2026) it is MCPServer. The standalone FastMCP project is a separate library with more features.

Adapted from the MCP workshop starter (Jan). SDK: https://github.com/modelcontextprotocol/python-sdk

Bridge: the server runs. What happens when an agent connects to it?
-->

---
layout: section
class: course-divider
title: "MCP · Design tools for the model"
---

<p class="section-index">MCP · Part 2 of 3</p>

# Design tools for the model

<!--
Part 2 of 3, about 15 min: every tool enters the window twice, its definition up front and its result when it runs. Tool lists fill the window, so load definitions when the task needs them. Shape tools around tasks, write the five parts of each tool for the model, and test them on real tickets.

What to remember from this part: connect few servers, load definitions late, write a few task-shaped tools that return little, and read the transcripts to see if they work.
-->

---
layout: default
title: Two requests do all the work, list and call
label: 'Design tools for the model'
class: sm
clicks: 2
---

# Two requests do all the work: list and call

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-m06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g v-for="(s, i) in ['connect', 'tools/list', 'ticket', 'tools/call', 'answer']" :key="s">
    <g :class="(i === 1 && $clicks === 1) || (i === 3 && $clicks === 2) ? 'dg-slab-v' : (i === 1 || i === 3) ? 'dg-slab' : 'dg-slab-s'">
      <rect :x="300 + i * 114" y="14" width="98" height="32" rx="6"/>
      <text :x="349 + i * 114" y="35" text-anchor="middle" :style="{ fontFamily: (i === 1 || i === 3) ? 'ui-monospace,Menlo,monospace' : 'inherit', fontSize: '14px' }">{{ s }}</text>
    </g>
    <path v-if="i < 4" :d="`M${399 + i * 114} 30 H${409 + i * 114}`" class="dg-line g" marker-end="url(#arrg-m06)"/>
  </g>
  <text x="140" y="54" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="40" y="66" width="200" height="276" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="52" y="300" width="176" height="30" rx="5"/><text x="140" y="320" text-anchor="middle">instructions</text></g>
  <g v-click="1">
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'" :style="{ transformBox: 'fill-box', transformOrigin: 'center', transform: $clicks >= 1 ? 'none' : 'translate(323px, -227px) scale(0.5)', transition: 'transform 0.8s ease-in-out' }"><rect x="52" y="218" width="176" height="78" rx="5"/><text x="140" y="262" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-s" :style="{ opacity: $clicks >= 1 ? 1 : 0, transform: $clicks >= 1 ? 'none' : 'translateY(-30px)', transition: 'transform 0.5s ease-out 0.8s, opacity 0.4s 0.8s' }"><rect x="52" y="188" width="176" height="26" rx="5"/><text x="140" y="206" text-anchor="middle">ticket</text></g>
    <path d="M254 218 h8 V296 h-8" class="dg-line" :class="$clicks === 1 ? 'v' : ''"/>
    <text x="280" y="246" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 1 ? '#543edc' : '#080635' }">Definitions</text>
    <text x="280" y="268" class="dg-note">name, description and inputs of every tool,</text>
    <text x="280" y="288" class="dg-note">in every model call, used or not</text>
  </g>
  <g v-click="2">
    <g class="dg-slab-v" :style="{ transformBox: 'fill-box', transformOrigin: 'center', transform: $clicks >= 2 ? 'none' : 'translate(551px, -114px) scale(0.5)', transition: 'transform 0.8s ease-in-out' }"><rect x="52" y="160" width="176" height="24" rx="5"/><text x="140" y="177" text-anchor="middle">tool call</text><rect x="52" y="104" width="176" height="52" rx="5"/><text x="140" y="135" text-anchor="middle">tool result</text></g>
    <path d="M254 104 h8 V184 h-8" class="dg-line v"/>
    <text x="280" y="138" class="dg-b dg-violet" style="font-size:17px">Results</text>
    <text x="280" y="160" class="dg-note">whatever the tool returns, every time it runs</text>
    <text x="280" y="334" class="dg-b dg-violet" style="font-size:19px">So every tool costs window twice.</text>
  </g>
</svg>

<!--
~2.5 min. The server is written. What happens when an agent connects to it? Underneath, almost everything happens through two requests. If it helps, use a restaurant (the menu is not on the slide): first you read the menu, then you order.

When the host connects to a server, it asks for the server's tools: tools/list. That is reading the menu.
[click] The answer is a list of definitions: for each tool a name, a description and a schema of its inputs. The host puts all of them in the window, next to the instructions, before the customer says anything. They stay there for every model call in the session, whether a tool is used or not. That is how the model knows the tools exist: it can only order what is on the menu. Then the ticket arrives on top.

The model decides to call a tool, say shipment for order 4417.
[click] The call goes out as tools/call: the order. The server runs it and the result comes back into the window. A result is as big as the tool makes it: one line, or 180 tracking events.

So every tool costs window twice: its definition up front, all the time, and its result every time it is called. That is why MCP is a context-engineering topic, and the rest of this part is about keeping both small: first the definitions, then the results.

Idea from the skills-and-MCP client workshop, "What happens in a tool call?" (Ege, Jan).

Bridge: start with the definitions. What happens when we connect a server for every system?
-->

---
layout: default
title: A few servers take a quarter of the window
label: 'Design tools for the model'
class: sm
clicks: 4
---

# A few servers take a quarter of the window

<svg class="dg" viewBox="0 0 868 380">
  <text x="220" y="26" text-anchor="middle" class="dg-cap">CONTEXT WINDOW · 200K TOKENS</text>
  <rect x="120" y="40" width="200" height="300" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="132" y="320" width="176" height="10" rx="3"/></g>
  <text x="110" y="329" text-anchor="end" class="dg-note">instructions</text>
  <g v-for="(d, i) in [{ n: 'orders', y: 297, c: 1 }, { n: 'shipping', y: 276, c: 1 }, { n: 'payments', y: 255, c: 2 }, { n: 'returns', y: 234, c: 2 }]" :key="d.n">
    <g v-click="d.c">
      <g :class="$clicks === d.c || $clicks === 4 ? 'dg-slab-v' : 'dg-slab'" :style="{ transform: $clicks >= d.c ? 'none' : 'translateY(-60px)', transition: `transform 0.55s ease-out ${0.08 * i}s` }"><rect x="132" :y="d.y" width="176" height="19" rx="3"/><text x="220" :y="d.y + 14" text-anchor="middle" style="font-size:13px">{{ d.n }} server</text></g>
    </g>
  </g>
  <g v-click="2">
    <path d="M100 233 h-8 V316 h8" class="dg-line g"/>
    <text x="84" y="270" text-anchor="end" class="dg-b" style="font-size:17px">~55K</text>
    <text x="84" y="290" text-anchor="end" class="dg-note">58 tools</text>
  </g>
  <g v-click="3">
    <g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 3 ? 'none' : 'translateY(-60px)', transition: 'transform 0.55s ease-out' }"><rect x="132" y="222" width="176" height="8" rx="3"/></g>
    <path d="M314 226 H336" class="dg-line" :class="$clicks === 3 ? 'v' : 'g'"/>
    <text x="346" y="224" class="dg-b" :style="{ fontSize: '17px', fill: $clicks === 3 ? '#543edc' : '#080635' }">“My headphones arrived broken …”</text>
    <text x="346" y="246" class="dg-note">arrives after ~55K tokens of tool list</text>
  </g>
  <g v-click="4">
    <text x="346" y="96" class="dg-cap dg-violet">TOOL BLOAT</text>
    <text x="346" y="124" style="font-size:18px">every connected tool's definition takes room in every call,</text>
    <text x="346" y="150" style="font-size:18px">used or not, and blurs the choice</text>
  </g>
</svg>

<p class="sm-src">Five servers, 58 tools, ~55K tokens. Source: Anthropic, <a href="https://www.anthropic.com/engineering/advanced-tool-use">Introducing advanced tool use</a>, Nov 2025</p>

<!--
~2 min. Say we solve the integration problem the easy way: we connect a full MCP server for each of the four systems: Shopify's and Stripe's, and one generated from each in-house API. Each server ships everything its system's API can do: orders (search, details, edits, cancellations, invoices), shipping (tracking, labels, pickups, carrier rules), payments (charges, refunds, disputes, payouts), returns (labels, inspections, restocking). The support agent needs a handful of those tools for this ticket.

[click] Orders and shipping.
[click] Payments and returns. Anthropic measured a real setup of this kind: five servers, 58 tools, about 55,000 tokens of definitions. Their servers were developer tools (GitHub, Slack, Sentry, Grafana, Splunk), not a store's systems, and the size varies a lot per server: GitHub alone was 35 tools and about 26,000 tokens, the smallest about 2,000. The slide draws our four servers the same size and uses that measured total as the order of size; the source line says so.

[click] Then the customer's ticket arrives. It arrives after about 55,000 tokens of tool list: more than a quarter of a 200K window, before the customer has typed a word. Back to the menu: this is a 50-page menu, handed over before you sit down. (Claude Code users: /context shows this number for your own setup.)

[click] This has a name: tool bloat. It costs twice. Room: those tokens are in every call, so less space for the work, and higher cost and latency. Quality: the model has to pick the right tool among dozens of similar ones (the orders and returns servers both have a search, a details and a create tool). With more tools, it picks the wrong one more often, or passes the wrong arguments. That is the Introduction's lesson again: more in the window makes the answers worse.

Vendors know this: in October 2025 GitHub cut the default toolset of its server from 102 tools and 64,600 tokens to 52 tools and 30,300 tokens. https://github.com/github/github-mcp-server/pull/1159

Production note (Jesús): a knowledge agent we built for a client, serving thousands of users, hit exactly this. Tool descriptions in every context made it slow under load, and the fix was loading capabilities on demand. That is the next slide.
-->

---
layout: default
title: Load tool definitions when the task needs them
label: 'Design tools for the model'
class: sm
clicks: 4
---

# Load tool definitions when the task needs them

<svg class="dg" viewBox="0 0 868 330" style="width: 88%; display: block; margin: 0 auto">
  <text x="200" y="22" text-anchor="middle" class="dg-cap">ANOTHER SETUP · ~72K OF DEFINITIONS</text>
  <rect x="110" y="34" width="180" height="250" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="122" y="266" width="156" height="8" rx="3"/><rect x="122" y="181" width="156" height="83" rx="4"/><text x="200" y="218" text-anchor="middle">definitions of</text><text x="200" y="238" text-anchor="middle">50+ tools</text></g>
  <text x="100" y="275" text-anchor="end" class="dg-note" style="font-size:15px">instructions</text>
  <text x="200" y="320" text-anchor="middle" class="dg-serif" style="font-size:28px">~77K</text>
  <g v-click="1">
    <text x="470" y="22" text-anchor="middle" class="dg-cap dg-violet">TOOL SEARCH</text>
    <rect x="380" y="34" width="180" height="250" rx="12" class="dg-window"/>
    <g class="dg-slab"><rect x="392" y="266" width="156" height="8" rx="3"/></g>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'" :style="{ transform: $clicks >= 1 ? 'none' : 'translateY(-60px)', transition: 'transform 0.55s ease-out 0.2s' }"><rect x="392" y="256" width="156" height="8" rx="3"/></g>
    <path d="M552 260 C 576 260, 572 196, 594 196" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'"/>
    <text x="604" y="200" class="dg-b" :style="{ fontSize: '17px', fill: $clicks === 1 ? '#543edc' : '#080635' }">Tool search</text>
    <text x="604" y="222" class="dg-note">the model starts with a search tool,</text>
    <text x="604" y="242" class="dg-note">not the definitions</text>
  </g>
  <g v-click="2">
    <g class="dg-slab-v" :style="{ transform: $clicks >= 2 ? 'none' : 'translateY(-60px)', transition: 'transform 0.55s ease-out' }"><rect x="392" y="246" width="156" height="8" rx="3"/></g>
    <path d="M552 250 C 576 250, 572 280, 594 280" class="dg-line v"/>
    <text x="604" y="284" class="dg-b dg-violet" style="font-size:17px">It loads the definitions</text>
    <text x="604" y="306" class="dg-note">of the 3–5 tools it needs</text>
    <text x="470" y="320" text-anchor="middle" class="dg-serif dg-violet" style="font-size:28px">~8.7K</text>
  </g>
  <g v-click="3">
    <text x="604" y="56" class="dg-cap">ACCURACY ALSO ROSE</text>
    <text x="604" y="96" class="dg-serif dg-violet" style="font-size:34px">79.5% → 88.1%</text>
    <text x="604" y="122" class="dg-note">one model, one MCP evaluation</text>
  </g>
</svg>

<p v-click="4" class="sm-say" style="margin-top: 0.4rem">Connect only the servers the agent uses. Load their tools on search.</p>

<p class="sm-src">Context use before any work, 200K window. Source: Anthropic, <a href="https://www.anthropic.com/engineering/advanced-tool-use">Introducing advanced tool use</a>, Nov 2025</p>

<!--
~3 min. The fix for tool bloat is the same move as in the Introduction: load it just in time. Back to the restaurant: instead of handing you the 50-page menu, the waiter asks what you feel like and brings the three dishes that fit.

Left: a second, bigger test from the same post, with 50+ MCP tools loaded up front: about 72,000 tokens of definitions, 77,000 in total before any work starts. Bigger than the servers of the last slide, the same order of size.

[click] Tool search: the model starts with a search tool instead of the definitions. When it needs the delivery date, it searches for "delivery".
[click] Only the matching definitions get loaded, typically three to five tools, about 3,000 tokens. For our ticket the agent loads shipment, return_label and refund. Total: about 8,700 tokens, so most of the window stays free.

[click] And the model gets better at picking tools, because it chooses among a handful instead of fifty. On Anthropic's internal MCP evaluation, Opus 4.5 went from 79.5% to 88.1% correct (Opus 4: 49% to 74%). That is one vendor testing its own models on its own evaluation; we have not seen it reproduced independently.

This is not one vendor's trick. The pattern is "defer loading, then search": the Claude API and Claude Code do it (on by default for MCP tools in Claude Code), OpenAI's Responses API has a tool_search tool where you mark functions or whole MCP servers with defer_loading (GPT-5.4 and newer), and frameworks such as LangChain wrap it. Some teams build their own: a retrieval step over the tool descriptions. The risk there is the RAG risk: if the search misses, the model never sees the tool it needed.
OpenAI guide: https://developers.openai.com/api/docs/guides/tools-tool-search

The price: one extra step, the search, before the first call to a new tool.

[click] And before any of that, the cheapest lever: connect fewer servers. Many servers group their tools into toolsets you can switch on one by one (GitHub's server has a read-only mode and one toolset per area). Then defer what is left: deferring means the definition stays out of the window until a search loads it.

Ask the room: which servers do you have connected right now, and how many of their tools did you use this week?

Bridge: fewer definitions in the window. Now make the ones that stay good.
-->

---
layout: default
title: Design tools around tasks, not endpoints
label: 'Design tools for the model'
class: sm
clicks: 2
---

# Design tools around tasks, not endpoints

<svg class="dg" viewBox="0 0 868 300" style="margin-top: 0.6rem">
  <g v-for="(p, side) in [0, 458]" :key="'p' + p" :style="{ opacity: side === 0 || $clicks >= 1 ? 1 : 0, transition: 'opacity 0.5s' }">
    <text :x="p" y="14" class="dg-cap" :class="side === 1 ? 'dg-violet' : ''">{{ ['MIRROR THE API', 'DESIGN FOR THE AGENT'][side] }}</text>
    <text :x="p" y="38" class="dg-note" style="font-size:12px">tools the agent sees</text>
    <text :x="p + 250" y="38" class="dg-note" style="font-size:12px">the API</text>
    <g v-for="(e, j) in ['GET /customers', 'GET /charges', 'GET /charges/:id', 'POST /refunds', 'GET /refunds', 'POST /disputes', 'GET /payouts', 'GET /balance']" :key="e" :style="{ opacity: side === 1 && j > 3 ? 0.4 : 1 }">
      <rect :x="p + 250" :y="48 + j * 28" width="158" height="22" rx="4" style="fill:#efeef4"/>
      <text :x="p + 262" :y="63 + j * 28" style="font-family:ui-monospace,Menlo,monospace;font-size:11.5px;fill:#5f5b78">{{ e }}</text>
    </g>
  </g>
  <g v-for="(t, j) in ['list_customers', 'list_charges', 'get_charge', 'create_refund', 'list_refunds', 'create_dispute', 'list_payouts', 'get_balance']" :key="t">
    <path :d="`M150 ${59 + j * 28} H250`" class="dg-line g" style="stroke-width:1.5"/>
    <rect x="0" :y="48 + j * 28" width="150" height="22" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.2"/>
    <text x="12" :y="63 + j * 28" style="font-family:ui-monospace,Menlo,monospace;font-size:11.5px;fill:#080635">{{ t }}</text>
  </g>
  <text x="0" y="294" class="dg-b" style="font-size:16px">8 endpoints → 8 tools</text>
  <text x="180" y="294" class="dg-note">one per endpoint</text>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.5s' }">
    <path d="M434 0 V300" class="dg-line g dash"/>
    <g class="dg-line v" style="stroke-width:1.5">
      <path v-for="j in [0, 1, 2]" :key="'f' + j" :d="`M618 100 C 668 100, 660 ${59 + j * 28}, 708 ${59 + j * 28}`"/>
      <path v-for="j in [2, 3]" :key="'r' + j" :d="`M618 200 C 668 200, 660 ${59 + j * 28}, 708 ${59 + j * 28}`"/>
    </g>
    <g v-for="(t, i) in [['find_charges', 'by order · one line back', 100], ['refund', 'checks the order total', 200]]" :key="t[0]">
      <rect x="458" :y="t[2] - 30" width="160" height="60" rx="8" style="fill:#543edc"/>
      <text x="472" :y="t[2] - 6" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:#fff;font-weight:700">{{ t[0] }}</text>
      <text x="472" :y="t[2] + 16" style="font-size:12px;fill:#e4dffb">{{ t[1] }}</text>
    </g>
    <text x="458" y="294" class="dg-b dg-violet" style="font-size:16px">8 endpoints → 2 tools</text>
    <text x="638" y="294" class="dg-note">one per task</text>
  </g>
</svg>

<p v-click="2" class="sm-say" style="margin-top: 0.6rem">Don't copy the API. Give the agent one tool per task it does.</p>

<p class="sm-src">Source: Stijn Janssens, <a href="https://medium.com/datamindedbe/from-idea-to-implementation-building-an-mcp-server-for-our-data-product-portal-f130e71c0a21">Building an MCP server for our Data Product Portal</a>, Oct 2025</p>

<!--
~3 min. Tool search keeps the definitions you don't use out of the window. What is left is the design of the tools you do use, starting with the big cut: which tools should exist at all?

Left: the tempting shortcut. Most systems have an OpenAPI spec, and generators turn every endpoint into an MCP tool. Here eight endpoints of a payments API become eight tools, each a copy of one endpoint; a real payments API has dozens more. The tools come with descriptions written for developers (the API docs), full JSON responses and bare HTTP errors. To refund one order, the agent has to chain them itself: find the customer, list the charges, get the charge, create the refund. Four calls, four full results in the window, and four chances to pick the wrong tool or pass the wrong id.

Stijn did exactly this when he built an MCP server for our Data Product Portal: "Every endpoint instantly became a tool." The result was "bloated, noisy, and confusing for the LLM. It couldn't pick the right tool." Some models couldn't even call a tool before hitting their token limit. He wrote the tools by hand instead, exposing only what mattered, and it worked much better.

[click] Right: the same API, with tools designed for what the agent does. find_charges takes the facts from the ticket (order 4417, the last 30 days), calls three endpoints itself, and returns the matching charge in one line, with a way to get the next page. refund checks the amount against the order total before it calls the API; if the agent asks for too much, it gets an error that says what to do ("refund at most 89.00, the order total") instead of a bare 400. The four endpoints the support agent never needs are not tools at all.

That is the cut: one tool per task, not one per endpoint. One reminder on results: when you use someone else's server, check how big its results are. Some hosts protect themselves (one example: Claude Code warns above 10,000 tokens per MCP result and cuts at 25,000); your own agent may not.

[click] Stijn's tip: start small. Pick the three to five most valuable tools, get those working, then add.

More: Anthropic, Writing effective tools for agents, https://www.anthropic.com/engineering/writing-tools-for-agents (Sep 2025)
Example in the spirit of the sparse vs rich spec exercise in the Exposing APIs skill boost (Casper).

Bridge: that is the set of tools. Now one of them up close: what makes a single tool easy for the model to use?
-->

---
layout: default
title: Write every part of a tool for the model
label: 'Design tools for the model'
class: sm
clicks: 1
---

# Write every part of a tool for the model

<svg class="dg" viewBox="0 0 868 300" style="margin-top: 0.8rem">
  <rect x="0" y="0" width="470" height="300" rx="12" style="fill:#f3f3f7"/>
  <path v-for="y in [60, 128, 180, 240]" :key="y" :d="`M18 ${y} H452`" style="stroke:#e4e3ec;stroke-width:1.2"/>
  <text v-for="r in [['NAME', 36], ['DESCRIPTION', 100], ['INPUTS', 160], ['RESULT', 216], ['ERROR', 276]]" :key="r[0]" x="20" :y="r[1]" class="dg-cap">{{ r[0] }}</text>
  <text x="140" y="37" style="font-family:ui-monospace,Menlo,monospace;font-size:16px;fill:#080635;font-weight:700">shipment</text>
  <text x="140" y="92" style="font-size:14px;fill:#080635">Where a parcel is, or when it arrived.</text>
  <text x="140" y="112" style="font-size:14px;fill:#080635">Use it before you answer about a delivery.</text>
  <text x="140" y="160" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;fill:#080635">order_id: string, e.g. "4417"</text>
  <text x="140" y="216" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;fill:#080635">"Order 4417: delivered 3 March"</text>
  <text x="140" y="276" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;fill:#080635">"No order #4417. Use digits: 4417"</text>
  <g v-for="(r, i) in [['short, and distinct across servers', 32], ['what it does and when to use it', 96], ['few, with the format spelled out', 156], ['only what the next step needs', 212], ['says what to try next', 272]]" :key="r[0]" :style="{ opacity: $clicks >= 1 ? 1 : 0, transform: $clicks >= 1 ? 'none' : 'translateX(-16px)', transition: `opacity 0.4s ${i * 0.12}s, transform 0.4s ${i * 0.12}s` }">
    <path :d="`M478 ${r[1]} H512`" class="dg-line v"/>
    <circle cx="478" :cy="r[1]" r="3.5" style="fill:#543edc"/>
    <text x="524" :y="r[1] + 6" class="dg-b dg-violet" style="font-size:17px">{{ r[0] }}</text>
  </g>
</svg>

<p class="sm-src">Source: Anthropic, <a href="https://www.anthropic.com/engineering/writing-tools-for-agents">Writing effective tools for agents</a>, Sep 2025</p>

<!--
~1.5 min. We have the cut: a few task-shaped tools. Now one of them up close. Writing a tool was easy in Part 1; writing one the model uses well takes more. The model sees five parts of it and nothing else: not the code, not the API docs. So each part is written for the model. Left: the shipping tool from Part 1, with an error added.

[click] One rule per part.
- Name: short, and distinct across servers. If the orders server and the returns server both offer a tool called search, the model can't tell them apart: search_orders, search_returns.
- Description: what the tool does and when to use it. Anthropic's advice: write it as you would for a new colleague, and say the things you think are obvious. It is the only thing the model reads to decide whether to call the tool.
- Inputs: few, with clear names and the format spelled out: order_id, not id; "4417", not "#4417". A strict type (a number, a list of allowed values) helps more than words.
- Result: only what the next step needs, in words the model can use: a date, a status, and the id the next tool takes. Not the full record.
- Error: says what to try next. A bare 400 makes the model guess; "use digits: 4417" makes it retry correctly.

This is where the last slides land: name, description and inputs are the definition, which sits in the window as long as the tool is loaded; the result enters it every time the tool runs. Short and precise pays twice.

Source: https://www.anthropic.com/engineering/writing-tools-for-agents (Sep 2025)

Bridge: these are rules of thumb. How do you know your tools follow them? Watch the agent use them.
-->

---
layout: default
title: Test the tools on real tickets
label: 'Design tools for the model'
class: sm
clicks: 3
---

# Test the tools on real tickets

<svg class="dg" viewBox="0 0 868 78" style="margin-top: 0.6rem">
  <g v-for="(t, i) in ['real tickets', 'run the agent', 'read every call', 'fix the tool']" :key="t">
    <g :class="[2, 3, 1, 1][$clicks] === i ? 'dg-slab-v' : 'dg-slab'"><rect :x="8 + i * 220" y="4" width="190" height="40" rx="8" style="transition: fill 0.3s, stroke 0.3s"/><text :x="103 + i * 220" y="30" text-anchor="middle" style="font-size:16px">{{ t }}</text></g>
    <DgArrow v-if="i < 3" :d="`M${200 + i * 220} 24 H${226 + i * 220}`" />
  </g>
  <DgArrow d="M763 46 V64 H103 V50" tone="grey" />
</svg>

<div style="display: grid; grid-template-columns: 110px 1fr; row-gap: 14px; align-items: center; margin-top: 0.8rem; font-size: 20px; color: #080635">
  <span class="sm-cap">Read</span>
  <div class="sm-tag sm-plain" style="display: flex; align-items: center; gap: 16px; padding: 12px 18px"><code style="font-size: 17px">refund(amount="89 EUR")</code><span style="margin: 0; font-size: 18px; color: #8a88a3">→ error: invalid amount</span></div>
  <span v-click="1" class="sm-cap">Fix</span>
  <div v-click="1" class="sm-tag sm-plain" style="display: flex; align-items: center; gap: 16px; padding: 12px 18px"><span style="margin: 0; font-size: 18px; color: #8a88a3">description:</span><b style="font-size: 19px; color: #080635">amount is a number, e.g. 89.00</b></div>
  <span v-click="2" class="sm-cap">Again</span>
  <div v-click="2" class="sm-tag" style="display: flex; align-items: center; gap: 16px; padding: 12px 18px"><code style="font-size: 17px">refund(amount=89.00)</code><b style="margin: 0; font-size: 18px; color: #543edc">→ refunded</b></div>
</div>

<p v-click="3" class="sm-say" style="margin-top: 1.2rem">Most fixes are a better name, description or result.</p>

<p class="sm-src">Source: Anthropic, <a href="https://www.anthropic.com/engineering/writing-tools-for-agents">Writing effective tools for agents</a>, Sep 2025</p>

<!--
~2 min. The advice on the last two slides is a guess until you watch the model use the tools. The team that writes Claude's own tools works like this: build a quick prototype, then test it on real tasks.

The loop at the top. Take a set of real tickets from last month, say twenty, where you know the right outcome: refund or not, which label. Run the agent on each. Read the transcripts: every tool call, its arguments and its result, not only the final reply. Fix the tool. Run again and compare: was the ticket solved, and how many tool calls, tokens, tool errors and how much time did it take.

One turn of the loop. Read: the agent called refund with amount "89 EUR", a string with a currency, where the tool wants a number. The API answers with an invalid-amount error.
[click] Fix the tool, not the system prompt: the description now says the amount is a number, for example 89.00. (A stricter input schema helps too.)
[click] Run the same ticket again: refund(amount=89.00), refunded.

[click] Most fixes look like this one: a name, a description or a result. What to look for in the transcripts:
- Wrong tool: the model calls search_returns for a question about an order. The names overlap and the descriptions don't say when to use which.
- Wrong arguments: like this one. Say the format in the description and give an example. Anthropic reads many invalid-parameter errors the same way: clearer descriptions or better examples.
- Result too big: shipment returns all 180 tracking events. Filter on the server, one line per item, a way to get the next page.
- Too many calls: list the charges, then get the charge, then its status, for one answer. Merge them into one tool for the task. Lots of redundant calls can also mean the page size is wrong.

Anthropic reports that Claude Sonnet 3.5 reached the top score on SWE-bench Verified after precise refinements to its tool descriptions. Jesús's evaluation deck says the same from our projects: tell wrong tool from wrong arguments; the fix is usually a better tool description.

Two tips from the same post. Paste the transcripts into a coding agent and ask it to propose better descriptions; it is good at spotting what confused another model. And keep some tickets aside that you never tune on (a held-out set), so you don't fit the tools to your test set.

The Skills chapter uses the same loop for skills: test on real tasks first, then write.

Source: https://www.anthropic.com/engineering/writing-tools-for-agents (11 Sep 2025). Agent evaluation deck (Jesús).

Bridge: so far we assumed the tool should be an MCP server at all. Often it shouldn't.
-->

---
layout: section
class: course-divider
title: "MCP · MCP or not"
---

<p class="section-index">MCP · Part 3 of 3</p>

# MCP or not

<!--
Part 3 of 3, about 7.5 min: the question people ask most after a first MCP server. Is MCP the right way to give the agent this tool at all?

What to remember from this part: a server pays off when the agent has no shell, when users sign in as themselves, or when many agents share the tool. Otherwise a CLI or a plain function is often enough.
-->

---
layout: default
title: A CLI reaches the same system through a shell
label: 'MCP or not'
class: sm
clicks: 1
---

# A CLI reaches the same system through a shell

<div style="margin-top: 0.2rem">
  <div class="ix-cap">CLI · COMMAND-LINE INTERFACE</div>
  <div class="ix-line" style="font-size: 19px">A program you run by typing a command in a shell (a terminal), such as git, gh or aws.</div>
</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: 1.4rem">
  <div class="sm-tag" style="min-width: 0; padding: 14px 20px">
    <b style="font-family: 'El Messiri', Georgia, serif; font-size: 24px; margin-bottom: 6px">MCP server</b>
    <code style="width: fit-content; font-size: 15px; margin-bottom: 8px">return_label("4417", "broken")</code>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Up front</i><span>definitions, or on search</span></div>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Output</i><span>straight into the window</span></div>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Acts as</i><span>each signed-in user, if remote</span></div>
  </div>
  <div v-click="1" class="sm-tag sm-plain" style="min-width: 0; padding: 14px 20px">
    <b style="font-family: 'El Messiri', Georgia, serif; font-size: 24px; margin-bottom: 6px">CLI</b>
    <code style="width: fit-content; font-size: 15px; margin-bottom: 8px">returns label 4417 --reason broken</code>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Up front</i><span>a few lines on the CLI</span></div>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Output</i><span>filtered first, e.g. <code>| grep</code></span></div>
    <div class="sm-kv" style="grid-template-columns: 96px 1fr"><i>Acts as</i><span>whoever runs the shell</span></div>
  </div>
</div>
<p v-click="1" class="sm-say" style="margin-top: 1.2rem">A CLI is cheaper with a shell. A server knows who is asking.</p>

<!--
~2.5 min. MCP is not the only way to give an agent a tool. First the word, for anyone who hasn't used one: a CLI is a program you run by typing a command in a shell, the terminal, instead of clicking in an app. Most developer platforms ship one. Then the same question, asked two ways.

The example: send a return label for order 4417. Left: the returns system as an MCP server, like the one we built in Part 1. It offers a return_label tool, one tool per action; the model calls it with two arguments and gets one line back. Its definition sits in the window from the start, or after a tool search. Whatever the tool returns goes into the window as it is (some hosts, such as Claude Code, save very large results to a file instead). A remote server can sign in each user (OAuth), so the tool acts with that person's rights, and every call passes through one place you can log.

[click] Right: the same returns system, reached through a command-line program that the returns team ships. Many agents have one generic tool that runs shell commands: coding agents such as Claude Code, Codex and Cursor, and any agent you give a sandbox. With it, the agent types the command and reads the text that comes back. Up front the window holds only the shell tool and a few lines that tell the agent the CLI exists; the rest comes in when the agent runs it, or runs it with --help to learn the options. Small, not zero. For popular CLIs (git, gh, aws, the Databricks CLI, dbt) the model often knows the commands from training and doesn't even need --help.

The size difference can be large. Mario Zechner compared the Playwright MCP server, 21 tools and about 13,700 tokens of definitions, with the README of his own browser CLI: about 225 tokens. https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/

Output: the agent can filter it before it reads it. Pipe a long listing through grep or jq, keep the first ten lines with head, or chain three commands in one script, and only the end result enters the window. An MCP tool can't do that; its result is as small as the server makes it.

Acts as: the CLI runs with the rights of whoever is logged in on that machine, and its credentials sit wherever the agent runs. Fine on your laptop; on a shared, hosted agent that is one identity, and one set of secrets, for every user. That is the second question on the next slide.

And the CLI needs a shell: no shell, no CLI. That is the first question.

Click line: a CLI is cheaper when the agent has a shell; a server knows who is asking.

Bridge: so which one, and when is MCP worth the trouble?
-->

---
layout: default
title: Three questions decide if a tool needs a server
label: 'MCP or not'
class: sm
clicks: 4
---

# Three questions decide if a tool needs a server

<svg class="dg" viewBox="0 0 868 318" style="margin-top: 0.6rem">
  <g class="dg-slab-s"><rect x="25" y="0" width="120" height="30" rx="15"/><text x="85" y="20" text-anchor="middle" style="font-size:14px">a tool to add</text></g>
  <DgArrow d="M85 30 V58" tone="grey" />
  <g v-for="(q, i) in [['No shell', 'for the agent?', 'a chat assistant'], ['Acts as each', 'signed-in user?', 'refunds: own limit'], ['Used by other', 'agents or apps?', 'shipping: 3 agents'], ['A good CLI', 'exists?', 'returns']]" :key="i" :style="{ opacity: $clicks >= i ? 1 : 0, transition: 'opacity 0.4s' }">
    <template v-if="i > 0">
      <DgArrow :d="`M${i * 180 - 20} 115 H${i * 180 + 8}`" tone="grey" />
      <text :x="i * 180 - 6" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">no</text>
    </template>
    <polygon :points="`${85 + i * 180},60 ${160 + i * 180},115 ${85 + i * 180},170 ${10 + i * 180},115`" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text :x="85 + i * 180" y="112" text-anchor="middle" class="dg-b" style="font-size:14px">{{ q[0] }}</text>
    <text :x="85 + i * 180" y="130" text-anchor="middle" class="dg-b" style="font-size:14px">{{ q[1] }}</text>
    <DgArrow :d="`M${85 + i * 180} 170 V218`" :tone="i < 3 ? 'violet' : 'navy'" />
    <text :x="95 + i * 180" y="198" class="dg-note" style="font-size:13px">yes</text>
    <text :x="85 + i * 180" y="300" text-anchor="middle" class="dg-note" style="font-size:13px">{{ q[2] }}</text>
  </g>
  <g class="dg-slab-v"><rect x="10" y="220" height="50" rx="8" :style="{ width: [150, 330, 510][Math.min($clicks, 2)] + 'px', transition: 'width 0.4s' }"/><text :x="10 + [150, 330, 510][Math.min($clicks, 2)] / 2" y="251" text-anchor="middle" style="font-size:18px">MCP server</text></g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <g class="dg-slab"><rect x="550" y="220" width="150" height="50" rx="8"/><text x="625" y="251" text-anchor="middle" class="dg-b" style="font-size:18px">CLI</text></g>
    <DgArrow d="M700 115 H726" tone="grey" />
    <text x="713" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">no</text>
    <g class="dg-slab"><rect x="728" y="80" width="136" height="70" rx="8"/></g>
    <text x="796" y="108" text-anchor="middle" class="dg-b" style="font-size:16px">a plain tool</text>
    <text x="796" y="128" text-anchor="middle" class="dg-note" style="font-size:12px">a function in the</text>
    <text x="796" y="143" text-anchor="middle" class="dg-note" style="font-size:12px">agent’s own code</text>
  </g>
</svg>
<div v-click="4" style="display: flex; align-items: center; gap: 12px; margin-top: 1rem; flex-wrap: wrap">
  <span class="sm-cap">A server costs</span>
  <span class="sm-chip">all its tools in the window</span>
  <span class="sm-chip">a process to run</span>
  <span class="sm-chip">code and content you trust</span>
</div>

<style>
.sm-chip { font-size: 15px; color: #080635; background: #eeedf3; border-radius: 999px; padding: 5px 14px; }
</style>

<!--
~3 min. MCP is a protocol for sharing tools. It earns its place where sharing matters. Three questions, and one yes is enough.

Does the agent run without a shell? A chat assistant such as Claude.ai or ChatGPT, or an agent hosted by a vendor, can't run a CLI. It can connect to a remote MCP server.

[click] Must the tool act as each signed-in user? The support team also works in a chat assistant, and each person on it has their own refund limit. A remote payments server signs each one in through the host (OAuth), so the agent acts with that person's rights and can refund only up to that person's limit. A CLI acts as whoever logged in on that machine: fine on your laptop, but on a shared hosted agent that is one identity for every user. The question is about the tool, not the agent: a return label is the same whoever asks for it, so the returns tool doesn't need anyone's login.

[click] Will other agents or apps use the tool? Build it once, maintained by the team or the provider that knows the system, and every MCP host can use it. That was the 12 vs 7 picture at the start of the chapter. Our shipping tool is used by the support agent, the team's chat assistant and the developers' Claude Code.

[click] No to all three: one agent with a shell, a tool only it uses. Then the last question: is there a good CLI for it? If yes, use it. If not, write a plain tool: a function in the agent's own code, which every agent framework supports. For a tool this scoped, that is the least to build and run. A protocol between your agent and a server only it uses adds a process to run and gains nothing. And if no model decides when to call it (a nightly job always pulls the day's stuck parcels), that is ordinary code: call the API directly.

[click] And what you take on with every server you connect. All its tools in the window: a ready-made server ships every tool its API has, where your own function adds one (Part 1). A process to run and keep up to date, or someone else's that can go down. And code and content you trust: a server is someone else's code, and everything it returns enters the window, where text can steer the agent. That is the security side, which has its own course; here it is a reason to connect few servers you know.

When Mario Zechner benchmarked tools as an MCP server and as a CLI (120 runs over four tools, 30 per tool), both succeeded in every run at about the same cost. His conclusion: the protocol is just plumbing; what matters is the design of the tool. https://mariozechner.at/posts/2025-08-15-mcp-vs-cli/

A larger test points the same way. Scale AI (July 2026) ran 50 long enterprise tasks through MCP and through a CLI generated from the same tools. On the newest models (Opus 4.8, GPT-5.5) both did about as well. The CLI runs took two to three times more turns and were 20 to 40% slower. Cost went either way with the host: in Claude Code, which saves large MCP results to files, MCP was cheaper per solved task; in the OpenAI Agents SDK, which sends them inline, the CLI was. https://labs.scale.com/blog/mcp-vs-cli
Skip the "MCP uses 4 to 32 times more tokens" numbers you'll see online: they come from vendor benchmarks.

A practical order, from several guides: start with a function or a CLI, and turn it into a server when a second agent or app needs it. And a common pair: a CLI plus a skill that tells the agent how to use it well. Skills are tomorrow's chapter.
https://buildwithfern.com/post/mcp-vs-cli-api-access
https://evilmartians.com/chronicles/most-mcp-servers-dont-need-to-exist-your-case-might-be-an-exception

In the skills-and-MCP client workshop Ege and Jan put it as: prefer an established CLI when the agent has a shell; choose MCP when the server can do what the CLI can't, there is no shell, or MCP is the approved access route.

Ask the room: which of your current integrations would still need to be an MCP server by these questions?
-->

---
layout: default
title: Each system gets the interface that fits
label: 'MCP or not'
class: sm
clicks: 1
---

# Each system gets the interface that fits

<svg class="dg" viewBox="0 0 868 290">
  <rect x="214" y="6" width="440" height="84" rx="8" class="ix-tag"/><rect x="214" y="6" width="4" height="84" class="ix-bar"/>
  <IxGlyph kind="agent" :x="252" :y="48" :s="1.5" />
  <text x="282" y="40" class="dg-b" style="font-size:19px">support agent</text>
  <text x="282" y="66" class="dg-note">order · delivery date · refund · return label</text>
  <DgArrow d="M300 90 C 300 130, 106 120, 106 156" />
  <DgArrow d="M390 90 C 390 124, 324 124, 324 156" />
  <DgArrow d="M478 90 C 478 124, 542 124, 542 156" />
  <DgArrow d="M568 90 C 568 130, 760 120, 760 156" />
  <g v-for="(t, i) in [{ k: 'MCP SERVER', n: 'orders', s: 'Shopify’s, remote', c: 'every agent uses it' }, { k: 'MCP SERVER', n: 'payments', s: 'Stripe’s, remote', c: 'acts as each user' }, { k: 'MCP SERVER', n: 'shipping', s: 'ours, remote', c: 'three agents use it' }, { k: 'CLI', n: 'returns', s: 'the returns team’s', c: 'one agent · a CLI exists' }]" :key="t.n">
    <g class="dg-slab"><rect :x="4 + i * 218" y="160" width="204" height="118" rx="10"/></g>
    <text :x="106 + i * 218" y="186" text-anchor="middle" class="dg-cap">{{ t.k }}</text>
    <text :x="106 + i * 218" y="212" text-anchor="middle" class="dg-b" style="font-size:17px;font-family:ui-monospace,Menlo,monospace">{{ t.n }}</text>
    <text :x="106 + i * 218" y="238" text-anchor="middle" style="font-size:14px">{{ t.s }}</text>
    <text :x="106 + i * 218" y="262" text-anchor="middle" class="dg-b dg-violet" style="font-size:14px">{{ t.c }}</text>
  </g>
</svg>

<p v-click="1" class="sm-say" style="margin-top: 1.2rem">Choose per system: who uses the tool, and where the agent runs.</p>

<!--
~2 min. Back to the ticket from the start of the chapter, with the systems in place, chosen with the questions from the last slide. Under each system, in violet, the answer that decided it.

Orders: Shopify's remote MCP server, with filtered, paged results. All three agents look up orders, and Shopify already ships the server. It replaces our hand-written orders tool. Its definitions load on search.

Payments: Stripe's remote MCP server. Nothing to install, and each user signs in with their own account. The support agent's account can refund up to 100 euro per ticket; above that, a person approves. Its definitions load on search.

Shipping: the shipping server we wrote in Part 1, now deployed over HTTP as a remote server, because the team's chat assistant and the developers' Claude Code use the same tool. A local server only serves agents on the same machine. Its definition is small: one task-shaped tool.

Returns: a returns CLI. No to the three questions: the support agent runs where it has a shell, a return label is the same whoever asks, and it is the only agent that makes return labels. The returns team already ships a CLI, so that costs a few lines until the agent runs it. Without that CLI, it would be a plain function in the agent's code.

The result, the same rows as at the start: the agent sees the delivery on 3 March, 15 days ago, so the ticket is within the 30 days; it sends the return label and refunds the 89 euro. The window holds a few tool definitions instead of 55,000 tokens of them.

[click] So the choice is per system. Often both options exist: many vendors ship both a CLI and an MCP server; Astronomer, for example, ships the af CLI and an Airflow MCP server in one package (astro-airflow-mcp). In a chat app without a shell, you would pick the server. https://github.com/astronomer/agents/tree/main/astro-airflow-mcp

What is still wrong, to keep for tomorrow: the agent can now do everything, and it does it its own way. On this ticket it refunded before it sent the label; on the next one it skips the delivery check; and every reply has a different form. The support team has a fixed procedure for each kind of issue, and the agent doesn't know it. That is where the Skills chapter starts.

From the skills-and-MCP client workshop slide "Skills and MCP work together" (Ege, Jan).
-->

---
layout: default
title: What to remember about MCP
label: 'MCP'
class: sm
clicks: 3
---

# What to remember about MCP

<svg class="dg" viewBox="0 0 868 300" style="margin-top: 1.8rem">
  <g v-for="(lab, i) in [['MCP is the standard', 'to share tools', 'with agents'], ['Tools fill the window:', 'keep them few', 'and small'], ['Design tools', 'for the model,', 'not the API'], ['An MCP server when', 'shared, per-user', 'or no shell']]" :key="i">
    <g :style="{ opacity: $clicks >= i ? 1 : 0, transition: 'opacity 0.5s' }">
      <rect :x="4 + i * 218" y="6" width="204" height="288" rx="14" class="dg-frame" :style="{ stroke: $clicks === i ? '#543edc' : '#b4b2c6', strokeDasharray: 'none' }"/>
      <text v-for="(l, j) in lab" :key="j" :x="106 + i * 218" :y="234 - (lab.length - 2) * 12 + j * 24" text-anchor="middle" class="dg-b" style="font-size:16px" :style="{ fill: $clicks === i ? '#543edc' : '#080635' }">{{ l }}</text>
    </g>
  </g>
  <g>
    <g class="dg-line v" style="stroke-width:1.5">
      <path v-for="a in [60, 100, 140]" :key="'a' + a" :d="`M50 ${a} H96`"/>
      <path v-for="s in [58, 86, 114, 142]" :key="'s' + s" :d="`M118 ${s} H144`"/>
    </g>
    <IxGlyph v-for="a in [60, 100, 140]" :key="'g' + a" kind="agent" :x="38" :y="a" :s="0.9" />
    <rect x="96" y="40" width="22" height="120" rx="6" style="fill:#543edc"/>
    <g class="dg-slab-s"><rect v-for="s in [58, 86, 114, 142]" :key="'b' + s" x="144" :y="s - 8" width="48" height="16" rx="4"/></g>
  </g>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect x="250" y="34" width="80" height="140" rx="8" class="dg-window"/>
    <g class="dg-slab"><rect x="258" y="156" width="64" height="10" rx="2"/></g>
    <rect x="258" y="136" width="64" height="16" rx="3" style="fill:#543edc"/>
    <g class="dg-slab-s"><rect x="258" y="112" width="64" height="10" rx="2"/></g>
    <rect x="258" y="70" width="64" height="38" rx="3" style="fill:#543edc"/>
    <text x="340" y="148" class="dg-note" style="font-size:13px">up front</text>
    <text x="340" y="93" class="dg-note" style="font-size:13px">each run</text>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect v-for="k in 8" :key="'e' + k" x="584" :y="30 + (k - 1) * 18" width="44" height="10" rx="2" :style="{ fill: '#d9d6e8', opacity: k > 4 ? 0.45 : 1 }"/>
    <g class="dg-line v" style="stroke-width:1.5">
      <path v-for="k in [0, 1, 2]" :key="'f' + k" :d="`M526 66 C 556 66, 552 ${35 + k * 18}, 584 ${35 + k * 18}`"/>
      <path v-for="k in [2, 3]" :key="'r' + k" :d="`M526 120 C 556 120, 552 ${35 + k * 18}, 584 ${35 + k * 18}`"/>
    </g>
    <rect x="466" y="52" width="60" height="28" rx="5" style="fill:#543edc"/>
    <rect x="466" y="106" width="60" height="28" rx="5" style="fill:#543edc"/>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.5s' }">
    <IxGlyph kind="agent" :x="760" :y="52" :s="1.2" />
    <DgArrow d="M748 70 C 740 90, 720 96, 718 112" />
    <DgArrow d="M772 70 C 780 90, 800 96, 802 112" tone="grey" />
    <DgSlab :x="680" :y="120" :w="76" :h="38" :rx="8" label="MCP" tone="violet" />
    <DgSlab :x="764" :y="120" :w="76" :h="38" :rx="8" label="CLI" tone="soft" />
    <text x="718" y="180" text-anchor="middle" class="dg-note" style="font-size:13px">shared</text>
    <text x="802" y="180" text-anchor="middle" class="dg-note" style="font-size:13px">one agent</text>
  </g>
</svg>

<!--
~1 min. Four things to take home, one picture each from the chapter.

MCP is the standard to share tools with agents: one protocol connects any agent to any system, four servers instead of twelve tools. To the model, an MCP tool is still just a tool, with the same costs.

[click] Tools fill the window, twice: the definition up front, and the result every time the tool runs. Connect a few servers and suddenly a quarter of the window is gone before the ticket arrives. So keep them few: connect only what the task needs: few servers, only the toolsets you use, and tool search where your host offers it. And keep them small: return only what the next step needs.

[click] Design tools for the model, not the API. Think about how the model will use the tool: one tool per job the agent does, not one per endpoint, and every part (name, description, inputs, result, error) written for a reader that has only those. Then test them on real tickets and fix what the transcripts show.

[click] And an MCP server only when the tool is shared, the tool must act with each user's own login, or the agent has no shell. Otherwise a CLI if a good one exists, or a plain function in the agent's code.

Bridge: that ends day 1. The support agent now knows the store's rules and reaches its systems, and does each ticket its own way. Tomorrow starts with a recap, then Skills: the support team's procedures.
-->
