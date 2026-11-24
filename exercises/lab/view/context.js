// Turn one conversation into what the page draws. Used by the viewer page. Provided.
//
// A conversation is a list of turns; a turn is a list of events (see lab/view/__init__.py):
// "start", "call" (one model call, with the blocks of its window), "note", "end".
//
// CV.timeline(conv) returns the steps of the whole conversation, in time order, and marks
// in every call what is new since the call before. CV.slabs(call) groups the blocks of one
// call into the slabs of the window, as on the slides: instructions, tool list, ticket,
// then the tool calls and tool results.

const CV = (() => {
  const fmt = n => (n || 0).toLocaleString("en-US");
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const SYSTEM = { instructions: "instructions", tool_definition: "tool list" };
  const sum = blocks => blocks.reduce((s, b) => s + b.tokens, 0);

  // What the model wrote at this call: the tools it asked for, or the reply.
  function wrote(call) {
    const calls = call.response?.tool_calls || [];
    if (calls.length) return { tools: calls.map(c => ({ name: c.function.name, args: c.function.arguments })) };
    return { reply: call.response?.content || "" };
  }

  function timeline(conv) {
    const steps = [], calls = [];
    conv.turns.forEach((t, ti) => {
      steps.push({ type: "message", turn: ti, text: t.message, first: ti === 0 });
      const last = {};  // the call before, per agent
      for (const e of t.events) {
        if (e.type === "call") {
          const lane = e.agent || "main", prev = last[lane];
          const before = new Set(prev ? prev.blocks.map(b => b.id) : []);
          const now = new Set(e.blocks.map(b => b.id));
          e.blocks.forEach(b => b.isNew = !!prev && !before.has(b.id));
          e.dropped = prev ? prev.blocks.filter(b => !now.has(b.id)) : [];
          e.total = sum(e.blocks);
          e.system = sum(e.blocks.filter(b => SYSTEM[b.kind]));
          e.fresh = sum(e.blocks.filter(b => b.isNew));
          e.lane = lane; e.wrote = wrote(e); e.turn = ti; e.index = calls.length;
          last[lane] = e; calls.push(e);
          steps.push({ type: "call", turn: ti, call: e });
        } else if (e.type === "note") {
          steps.push({ type: "note", turn: ti, text: e.text });
        }
      }
      const bad = t.reply == null || /error|cancel/.test(t.status);
      steps.push({ type: "reply", turn: ti, text: t.reply ?? "No reply: the run stopped before the end.", bad });
    });
    return {
      steps, calls, lanes: [...new Set(calls.map(c => c.lane))],
      peak: Math.max(0, ...calls.map(c => c.total)), read: calls.reduce((s, c) => s + c.total, 0),
    };
  }

  // "tool result · read_orders", "ticket", "model turn · calls read_orders"
  function nameOf(b) {
    if (b.kind === "tool_result") return { kind: "tool result", detail: b.label };
    if (b.kind === "assistant") return /^calls /.test(b.label) ? { kind: "tool call", detail: b.label.slice(6) } : { kind: "the model wrote", detail: "" };
    if (b.kind === "ticket") return { kind: "ticket", detail: "" };
    if (b.kind === "user") return { kind: "message", detail: "" };
    return { kind: b.kind.replace(/_/g, " "), detail: b.label === b.kind ? "" : b.label };
  }

  // The slabs of one window, floor first. The system's blocks come in two groups, as on the slides.
  function slabs(call) {
    const out = [];
    for (const b of call.blocks) {
      const group = SYSTEM[b.kind], top = out[out.length - 1];
      if (group && top?.group === group) { top.parts.push(b); continue; }
      out.push(group ? { group, sys: true, parts: [b] } : { ...nameOf(b), parts: [b] });
    }
    for (const s of out) {
      s.tokens = sum(s.parts);
      s.colour = s.parts.some(p => p.isNew) && !s.group ? "new" : s.group === "instructions" ? "instr" : s.group ? "tools"
        : s.parts[0].kind === "ticket" || s.parts[0].kind === "user" ? "ticket" : "ctx";
      s.isNew = s.parts.some(p => p.isNew);
      if (s.group) {
        s.kind = s.group;
        const fresh = s.parts.filter(p => p.isNew).length;
        s.detail = s.group === "tool list" ? `${s.parts.length} tool${s.parts.length === 1 ? "" : "s"}` : "";
        if (fresh && fresh < s.parts.length) s.detail += `${s.detail ? ", " : ""}${fresh} new`;
      }
    }
    return out;
  }

  return { timeline, slabs, nameOf, fmt, esc };
})();
