~2 min. Same ticket, different shape. The documents stay outside the window, on the right: the policies and the past cases.

[click] The agent gets one new tool: a search over the policies and past cases. It writes a tool call with a query, here a query about the return rule for clothing, and the harness runs the search.

[click] The search returns three passages, not three documents: the line of the returns policy with the 30 days and the tags, the line of the return labels policy (the label is free, and support emails it), and one past case from January 2026 where the team accepted a return and emailed the label. Each passage carries its source, so the model can tell a current policy from an old one, and the reply can point to the rule it used. The window holds about the same as before, plus three short passages. (Exercise fixtures: `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`.)

[click] This is retrieval-augmented generation, RAG: a search retrieves the passages, they augment the window, and the model generates the reply from them. The name comes from a 2020 research paper by Lewis and others, which joined a model with a search over Wikipedia. https://arxiv.org/abs/2005.11401

This is the move from the introduction called "load it just in time": a tool that brings in only what the step needs, at the step that needs it. The consultant again: instead of the whole archive, the assistant fetches the two pages of the rule binder and the one closed file that answer the question, each marked with where it came from.

Bridge: that sounds free. It isn't.
