# Research: section A "What the agent sees" (slides/introduction, slides 2 to 5)

Verifier run 2026-11-23. Each quote below was checked word for word against a copy downloaded on 2026-11-23 (curl for the Anthropic, Claude Code and Figma pages; `gh` for the GitHub issues and discussion). Copies: `/private/tmp/claude-502/-Users-egeozanozyedek-Documents-dataminded-context-engineering/9fa99593-686d-4411-9d46-a1f088a2e230/scratchpad/verA/`.

## 1. Confirmed

### A1. Slide 5 (The whole order history): a tool that returns everything is a known mistake

All five findings are confirmed. Source: Anthropic, "Writing effective tools for agents — with agents", Ken Aizawa with colleagues, published 2025-09-11 (page metadata `datePublished`; `dateModified` 2026-10-13). https://www.anthropic.com/engineering/writing-tools-for-agents

1. Claim for the notes: A model provider's tool-design guide names this mistake. A tool that returns all contacts makes the agent read each one, token by token, and wastes its limited context on irrelevant information. The fix is a targeted tool: search_contacts instead of list_contacts. The orders tool that returns every order is the same mistake.
   - Quote: "if an LLM agent uses a tool that returns ALL contacts and then has to read through each one token-by-token, it's wasting its limited context space on irrelevant information (imagine searching for a contact in your address book by reading each page from top-to-bottom—that is, via brute-force search). [...] In the address book case, you might choose to implement a search_contacts or message_contact tool instead of a list_contacts tool."
   - Everyday comparison (from the source): reading the address book page by page to find one contact.
2. Claim for the notes: The guide says any tool response that can use up a lot of context needs pagination, range selection, filtering or truncation, with sensible defaults.
   - Quote: "We suggest implementing some combination of pagination, range selection, filtering, and/or truncation with sensible default parameter values for any tool responses that could use up lots of context."
3. Claim for the notes: One coding agent caps tool responses at 25,000 tokens by default. The guide expects context windows to grow, and the need for context-efficient tools to stay.
   - Quote: "For Claude Code, we restrict tool responses to 25,000 tokens by default. We expect the effective context length of agents to grow over time, but the need for context-efficient tools to remain."
   - Scope: one product's default, not a general rule. On the slide: "a coding agent's default cap: 25,000 tokens per tool response", with the citation line `Anthropic, Writing effective tools for agents, 2025`.
4. Claim for the notes: When a tool cuts a response, it should tell the agent how to narrow the call: many small, targeted searches instead of one broad search, or filters and pagination.
   - Quote: "If you choose to truncate responses, be sure to steer agents with helpful instructions. You can directly encourage agents to pursue more token-efficient strategies, like making many small and targeted searches instead of a single, broad search for a knowledge retrieval task. [...] Tool truncation and error responses can steer agents towards more token-efficient tool-use behaviors (using filters or pagination) or give examples of correctly formatted tool inputs."
5. Claim for the notes: The coding agent's current docs give a default limit of 25,000 tokens for MCP tool output and a warning above 10,000. A result over the limit does not go into the conversation: the agent saves it to a file and gets a message with the file path.
   - Quote: "Output warning threshold: the transcript viewer displays a warning when any MCP tool output exceeds a fixed 10,000 tokens [...] Default limit: the default maximum is 25,000 tokens [...] Over the limit: when a successful result with no image content exceeds the token limit, Claude Code saves it to a file and replaces it in the conversation with a message that names the file path, so Claude reads the file when it needs the content."
   - URL: https://code.claude.com/docs/en/mcp (section "MCP output limits and warnings"). Publisher: Anthropic, Claude Code docs. No date on the page; read 2026-11-23.
   - Scope: in the docs the 25,000 figure is for MCP tool output, changeable with `MAX_MCP_OUTPUT_TOKENS`. A second threshold also applies: a text result over 50,000 characters goes to a file whatever its token count. Do not say "the agent truncates it"; say "caps it" or "moves it out of the conversation".

Card Sources for slide 5:
- https://www.anthropic.com/engineering/writing-tools-for-agents
- https://code.claude.com/docs/en/mcp

### A2. Slide 5: published cases where one tool result was too large for the agent

1. Claim for the card and notes: A database MCP server's security check returns one list of findings. On a standard project the list came to 28,254 tokens, a little over the coding agent's 25,000-token cap for one tool result, so the call failed and the agent got nothing.
   - Quote: "Using Claude Code, the `get_advisors` MCP tool consistently returns responses that exceed the maximum allowed token limit (25,000 tokens), making it impossible to retrieve advisor information programmatically. The tool fails with \"MCP tool 'get_advisors' response (28254 tokens) exceeds maximum allowed tokens (25000)\" error."
   - URL: https://github.com/supabase/mcp/issues/124. Publisher: GitHub issue #124 in supabase/mcp, reported by user Thelastpoet, label bug. Date: 2025-08-11. State on 2026-11-23: open. The old repo name supabase-community/supabase-mcp now redirects to supabase/mcp.
   - Scope: "the agent got nothing" was the behaviour in August 2025. Current versions of that coding agent save an over-limit result to a file instead (see A1.5). Say "the call failed" in the past tense, about this case. A later comment on the issue (Brian-1812) says it "still happens on main", because the tool cannot filter or cap what it returns.
2. Claim for the notes: The reporter says a normal project is enough. Most real projects have enough findings to pass the limit, so the tool is unusable.
   - Quote: "This makes the get_advisors tool unusable for any project with a reasonable amount of data, as most real-world projects will have enough advisors (particularly missing RLS policies) to exceed the token limit."
   - Same URL and date.
3. Claim for the notes (reworded): A small developer tool built on a coding agent asked an issue tracker's MCP server for up to 100 issues, each with its full description. The host replaced the oversized result with a "saved to file" notice. The tool's parser found no list in the notice and reported an empty backlog, while the first page alone held 16 open tickets (9 backlog, 7 ready). No error showed.
   - Quote: "One page of 50 ENG issues from `mcp.linear.app` is about 75,000 characters; the host does not hand a result that size to the caller as JSON, it substitutes a notice (\"result … exceeds maximum allowed tokens … saved to <file>\"). `parseIssueList` finds no JSON array in that notice and returns `[]`, and `listLinearIssues` treats `[]` as a real answer. So an oversized page reads as an empty backlog, silently"
   - URL: https://github.com/heymichaelp/adddd/issues/14. Publisher: GitHub issue #14 in heymichaelp/adddd (a Claude Code plugin, repo created 2026-10-17, 0 stars). Date: 2026-10-28, closed the same day by PR #15 (merged 2026-10-28).
   - Wording fixes: the researcher's claim says "the agent reported an empty backlog". The source shows the plugin's own code (parseIssueList) misread the notice. Say "the tool reported", not "the agent". Say "the first page alone held 16 tickets", not "16 tickets were waiting": the source counts only the first page. Notes only: the repo is small and new.
4. Claim for the notes: The fix was a tool design fix: ask for fewer fields and page through the results. The same call with six fields and a limit of 5 came back in about 1,200 characters.
   - Quote: "`list_issues { team: \"ENG\", state: \"backlog\", limit: 5, fields: [id, uuid, title, status, statusType, priority] }`: 5 issues in about 1,200 characters, `hasNextPage: true`."
   - Same URL and date. Wording fix: the field list has six fields, not five.
5. Claim for the notes (reworded): A design-tool vendor's help pages show the same error: one design-context result of 351,378 tokens, about 14 times the coding agent's default cap of 25,000. Its advice: select a smaller part of the design.
   - Quote: "Error: MCP tool \"get_design_context\" response (351378 tokens) exceeds maximum allowed tokens (25000). Please use pagination, filtering, or limit parameters to reduce the response size."
   - URL: https://developers.figma.com/docs/figma-mcp-server/mcp-clients-issues ("How do I fix a token limit error in Claude Code?"). Publisher: Figma developer docs. No date on the page; read 2026-11-23.
   - Wording fixes: say "one design-context result", not "one full design dump". The page gives it as an example error ("You might see an error like this"), not a reported incident.
6. Claim for the notes: One coding agent caps one MCP tool result at 25,000 tokens by default and warns above 10,000. Above the cap it saves the result to a file and puts only the path in the context. Same quote, URL and scope as A1.5.

Wording for all A2 cases: say "larger than the agent's limit for one tool result", not "filled the context window". In every case the agent rejected the result or moved it to a file at its 25,000-token cap; the window did not overflow. Vendor names (Supabase, Linear, Figma) appear only in the screenshot and its citation line; under the card use a generic label, for example "database MCP server, security check list".

Card Sources for slide 5 (add to the A1 ones):
- https://github.com/supabase/mcp/issues/124
- https://github.com/heymichaelp/adddd/issues/14
- https://developers.figma.com/docs/figma-mcp-server/mcp-clients-issues

## 2. Refuted or unconfirmed

No finding is refuted. Every quote is on its page, word for word. These parts of the researcher's claim wording do not match the source and are corrected above:

- A2.3: "the agent reported an empty backlog" is too broad. The plugin's parser reported it. "16 tickets were waiting" counts only the first page.
- A2.4: "five fields" is wrong. The call lists six fields.
- A2.5: "one full design dump" is not in the source. The source names a design-context response and says to select a smaller part of the design.
- A2.1: "the agent gets nothing" is true only for the agent version of August 2025. Current docs say the result goes to a file.

## 3. For the speaker

- A7 (slide 5): Which ticket and which order do we use, from `exercises/store/fixtures/` and `tickets.json`? How many orders are in that customer's order history, and about how many tokens does the orders tool return for it? These values come from the exercise fixtures only and stay `[speaker: …]` placeholders until then.

## 4. Screenshot candidates

1. Slide 5, first choice: https://github.com/supabase/mcp/issues/124 (2025-08-11).
   - The audience must read the headline "get_advisors tool returns responses exceeding token limits without pagination support" and, in the first paragraph, "MCP tool 'get_advisors' response (28254 tokens) exceeds maximum allowed tokens (25000)".
   - Crop from the title to the end of the "Describe the bug" paragraph.
   - Why it lands: a known vendor's server fails on one list call, the error with both numbers is in the first lines, and the issue is still open. One glance: the list is larger than the cap, so the task fails.
   - Citation line: `Supabase MCP, GitHub issue #124, 2025`.
2. Slide 5, notes or backup: https://github.com/heymichaelp/adddd/issues/14 (2026-10-28).
   - The audience must read the headline ("... the host truncates the oversized result, and the parser reads the notice as an empty backlog") and, under "What happened", "the backlog is empty" next to "returns 9 Backlog and 7 Ready-for-Eng issues for the first page alone".
   - Why it lands: the clearest "broke the task without an error" story. Against it: a long headline, a small new repo, and an emoji in the first code block (crop above it, since the rules allow no emoji). Better in the notes.
3. Slide 5, fallback only: https://github.com/sooperset/mcp-atlassian/discussions/738 (2025-10-23).
   - The headline is the error itself: "exceeds maximum allowed tokens (25000). Please use pagination, filtering, or limit parameters to reduce the response size."
   - Against it: a one-line body with an emoji, no tool named, no answers.

## Not researched in this run

- A3 (slide 4): a source that the model API is stateless and the harness sends the full conversation, with every earlier tool result, at each turn (Anthropic "Context windows" docs or Messages API docs; optional Manus input-to-output ratio of about 100:1).
- A4 (slide 3): official docs that a tool definition is a name, a description and an input schema, that the harness runs the function and sends the result back as a message, and that tool definitions count as input tokens on every request.
- A5 (slide 2): a primary source that the model sees only its context window, of fixed maximum size, and only produces text; a tool call is text that the harness runs.
- A6 (slide 4): a published figure or definition of the agent loop (for example Anthropic, "Building effective agents", December 2024).
- A8 (slide 2): a source that a model's knowledge stops at a training cutoff date (a provider's model overview page).
