// Draw the context window of one turn. Used by the viewer page. Provided.
//
// A turn is a list of events (see support/view/__init__.py): "start", "call" (one model call,
// with its blocks), "note", "end". CV.model() groups the calls per agent and marks
// what is new since the call before; CV.runPanel() returns the HTML of one run.
//
// `ui` holds the view state: { sel: selected call per run, open: opened blocks per run }.

const CV = (() => {
  const KIND_NAMES = {
    instructions: "instructions", tool_definition: "tool definition", ticket: "ticket", brief: "brief", user: "message",
    assistant: "model turn", tool_result: "tool result", case_notes: "case notes", retrieved: "retrieved",
    skill: "skill", finding: "finding",
  };
  const KNOWN = new Set(Object.keys(KIND_NAMES));
  const kc = k => KNOWN.has(k) ? k : "other";
  const fill = k => `var(--k-${kc(k)})`;
  const stroke = k => `var(--s-${kc(k)})`;
  const fmt = n => (n || 0).toLocaleString("en-US");
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // "instructions · Your job", "tool result · read_orders", "ticket"
  function name(b) {
    const kind = KIND_NAMES[b.kind] || b.kind;
    return b.label && b.label !== b.kind && b.label !== kind ? `${kind} · ${b.label}` : kind;
  }

  function newUi() {
    return { sel: {}, open: {} };
  }

  function model(evts) {
    const start = evts.find(e => e.type === "start") || {};
    const end = evts.find(e => e.type === "end");
    const calls = evts.filter(e => e.type === "call");
    const lanes = [];
    for (const c of calls) {
      c.total = c.blocks.reduce((s, b) => s + b.tokens, 0);
      const lname = c.agent || "main";
      let lane = lanes.find(l => l.name === lname);
      if (!lane) lanes.push(lane = { name: lname, calls: [] });
      const prev = lane.calls[lane.calls.length - 1];
      const before = new Set(prev ? prev.blocks.map(b => b.id) : []);
      const now = new Set(c.blocks.map(b => b.id));
      c.blocks.forEach(b => b.isNew = !!prev && !before.has(b.id));
      c.dropped = prev ? prev.blocks.filter(b => !now.has(b.id)) : [];
      lane.calls.push(c);
    }
    return {
      start, end, calls, lanes, notes: evts.filter(e => e.type === "note"),
      peak: Math.max(0, ...calls.map(c => c.total)), read: calls.reduce((s, c) => s + c.total, 0),
    };
  }

  // Every run shown on a page shares one scale: the largest window among them.
  function scaleMax(models) {
    return Math.max(1, ...models.map(m => m.peak));
  }

  function stack(blocks, height, max, labelled) {
    let y = 0, html = "";
    for (const [i, b] of blocks.entries()) {
      const h = b.tokens ? Math.max(1, b.tokens / max * height) : 0;
      if (!h) continue;
      const tip = `${name(b)} · ${fmt(b.tokens)} tokens${b.isNew ? " · new" : ""}`;
      const text = labelled && h >= 15 ? `${esc(b.label)} · ${fmt(b.tokens)}` : "";
      html += `<div class="slab${b.isNew ? " new" : ""}" data-i="${i}" title="${esc(tip)}"
        style="bottom:${y}px;height:${h}px;background:${fill(b.kind)};color:${stroke(b.kind)}">${text}</div>`;
      y += h;
    }
    return html;
  }

  // opts: { title, reply: show the reply (default true) }
  function runPanel(runId, m, max, ui, opts = {}) {
    const lane0 = m.lanes[0];
    if (!ui.sel[runId] && lane0) ui.sel[runId] = { lane: lane0.name, n: lane0.calls.length };
    const sel = ui.sel[runId];
    const lane = m.lanes.find(l => l.name === sel?.lane) || lane0;
    const call = lane?.calls.find(c => c.n === sel?.n) || lane?.calls[lane.calls.length - 1];
    const SMALL = 150, BIG = 440;

    let html = `<section class="run" data-run="${esc(runId)}">`;
    if (opts.title) html += `<h2>${esc(opts.title)}</h2>`;
    html += `<div class="stats">
        <div class="stat" title="The most tokens in the window at one model call."><b>${fmt(m.peak)}</b><span>tokens in the fullest window</span></div>
        <div class="stat" title="The model rereads the whole window at every call: the sum over all calls, of every agent."><b>${fmt(m.read)}</b><span>tokens read over the run</span></div>
        ${m.end?.seconds != null ? `<div class="stat" title="From the message to the reply."><b>${m.end.seconds}</b><span>seconds</span></div>` : ""}
      </div>`;

    for (const l of m.lanes) {
      const lpeak = Math.max(0, ...l.calls.map(c => c.total)), lread = l.calls.reduce((s, c) => s + c.total, 0);
      const lstats = `${l.calls.length} call${l.calls.length === 1 ? "" : "s"} · fullest window ${fmt(lpeak)} · read ${fmt(lread)} tokens`;
      html += `<div class="lane">${m.lanes.length > 1 ? `<div class="lane-name"><b>${esc(l.name)}</b>${lstats}</div>` : ""}<div class="strip">`;
      for (const c of l.calls) {
        const isSel = call && l.name === lane.name && c.n === call.n;
        html += `<div class="col${isSel ? " sel" : ""}" data-lane="${esc(l.name)}" data-n="${c.n}" title="model call ${c.n}: ${fmt(c.total)} tokens">
          <span class="tot">${c.total >= 1000 ? (c.total / 1000).toFixed(1) + "k" : c.total}</span>
          <div class="frame" style="width:30px;height:${SMALL}px">${stack(c.blocks, SMALL, max, false)}</div>
          <span class="num">${c.n}</span></div>`;
      }
      html += `</div></div>`;
    }

    if (call) {
      const open = ui.open[runId] || {};
      html += `<div class="detail">
        <div class="big">
          <div class="frame" style="width:100%;height:${BIG}px">${stack(call.blocks, BIG, max, true)}</div>
          <div class="cap">Model call ${call.n} of ${lane.calls.length} · ${fmt(call.total)} tokens</div>
        </div>
        <div>`;
      if (call.dropped.length) {
        const t = call.dropped.reduce((s, b) => s + b.tokens, 0);
        html += `<div class="dropped">Left the window since the last call: ${call.dropped.map(b => esc(name(b))).join(", ")} (${fmt(t)} tokens).</div>`;
      }
      html += `<div class="blocks">` + call.blocks.map((b, i) => `
          <div class="block${open[i] ? " open" : ""}" data-i="${i}">
            <div class="row"><i class="chip" style="background:${fill(b.kind)};border-color:${stroke(b.kind)}"></i>
              <span class="lab">${esc(name(b))}</span>
              <span>${b.isNew ? `<span class="badge">new</span>` : ""}</span><span class="tok">${fmt(b.tokens)}</span></div>
            ${open[i] ? `<pre>${esc(b.text)}</pre>` : ""}
          </div>`).join("") + `</div>`;
      html += `</div></div>`;
    } else {
      html += `<div class="dropped">No model calls in this run.</div>`;
    }

    for (const n of m.notes) html += `<div class="dropped">${esc(n.text)}</div>`;
    if (opts.reply !== false && m.end) html += `<div class="reply">${esc(m.end.reply)}</div>`;
    return html + `</section>`;
  }

  // Clicks inside run panels: pick a call, a slab or a block. Calls rerender() after.
  function bindClicks(root, ui, rerender) {
    root.addEventListener("click", e => {
      const run = e.target.closest(".run")?.dataset.run;
      if (!run) return;
      const col = e.target.closest(".col");
      if (col) { ui.sel[run] = { lane: col.dataset.lane, n: +col.dataset.n }; ui.open[run] = {}; return rerender(); }
      const slab = e.target.closest(".big .slab");
      if (slab) {
        ui.open[run] = { [slab.dataset.i]: true };
        Promise.resolve(rerender()).then(() => root.querySelector(
          `.run[data-run="${CSS.escape(run)}"] .block[data-i="${slab.dataset.i}"]`)?.scrollIntoView({ block: "nearest" }));
        return;
      }
      const row = e.target.closest(".block > .row");
      if (row) { const i = row.parentElement.dataset.i; const o = ui.open[run] ||= {}; o[i] = !o[i]; return rerender(); }
    });
  }

  return { model, scaleMax, runPanel, bindClicks, newUi, esc, fmt };
})();
