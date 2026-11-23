# Research B: The solution (chapter skills, slides 4 to 10)

Verified 2026-11-19. Method: raw page fetched with curl, text stripped, quote searched. Pages with no date show "undated, accessed 19 Nov 2026".

## 1. Confirmed

### G1, slide 5: history and tools

Say on slide 5 and in the notes:
- Anthropic launched Skills on 16 Oct 2025 as "folders that include instructions, scripts, and resources that Claude can load when needed".
- Anthropic published Agent Skills as an open standard on 18 Dec 2025.
- Anthropic, OpenAI, Microsoft (GitHub Copilot, VS Code) and Google (Gemini CLI) document support for the format in their own docs.

Sources:
- Launch. https://claude.com/blog/skills (Anthropic, 16 Oct 2025). Quote: "Skills are folders that include instructions, scripts, and resources that Claude can load when needed." The same page carries the update note: "published Agent Skills as an open standard for cross-platform portability. (December 18, 2025)". This is the exact wording; the earlier "paraphrase" gap is closed.
- Engineering article. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (Anthropic Engineering, 16 Oct 2025; page metadata datePublished 2025-10-16). The outline's URL under /research/ is the page's canonical link; the /engineering/ path also loads. Its related-articles box shows "Dec 18, 2025 Update: We've published Agent Skills as an open standard for cross-platform portability."
- The issue of 2025, exact quotes (two separate sentences, two places in the article):
  - "we need more composable, scalable, and portable ways to equip them with domain-specific expertise. This led us to create Agent Skills: organized folders of instructions, scripts, and resources that agents can discover and load dynamically to perform better at specific tasks."
  - "Instead of building fragmented, custom-designed agents for each use case, anyone can now specialize their agents with composable capabilities by capturing and sharing their procedural knowledge."
  - Do not join them with an ellipsis as a single quote (see section 2).
- Open standard site. https://agentskills.io (undated): "The Agent Skills format was originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products."
- Spec repo. github.com/agentskills/agentskills, GitHub API: created 2025-12-16T15:47:19Z, 147 commits, last push 2026-11-04. github.com/anthropics/skills created 2025-09-22. Do not put the repo date on a slide; 18 Dec is the announcement date.
- OpenAI. https://learn.chatgpt.com/docs/build-skills (undated): "Skills build on the open agent skills standard." and "The SKILL.md file must include name and description."
- Microsoft. https://code.visualstudio.com/docs/copilot/customization/agent-skills (undated): "Agent Skills is an open standard that works across multiple AI agents, including GitHub Copilot in VS Code, GitHub Copilot CLI, the GitHub Copilot app, and the experimental OpenAI Codex integration."
- Google. https://geminicli.com/docs/cli/skills/ (undated in my read): "Based on the Agent Skills open standard, a 'skill' is a self-contained directory that packages instructions and assets into a discoverable capability."

Card change: drop [verify] on the 18 Dec 2025 date. Keep [verify] on the full tool list (see section 2). Wording: "Anthropic, OpenAI, Microsoft and Google document support", never "every provider".

### G2, slide 7: front matter fields

Claim for the notes: the standard requires two fields, name and description. Four more are optional.

Source: https://agentskills.io/specification (undated, accessed 19 Nov 2026). Table, verbatim:
- name, Required Yes: "Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen."
- description, Required Yes: "Max 1024 characters. Non-empty. Describes what the skill does and when to use it."
- license, No. compatibility, No: "Max 500 characters. Indicates environment requirements ..." metadata, No: "Arbitrary key-value mapping for additional metadata (a map from string keys to string values)." allowed-tools, No: "Space-separated string of pre-approved tools the skill may use. (Experimental)". Page also says: "Experimental. Support for this field may vary between agent implementations".

Claude Code adds fields beyond the standard. https://code.claude.com/docs/en/skills (undated): "Claude Code extends the standard with additional features like invocation control, subagent execution, and dynamic context injection." and "Claude Code accepts every field in the table above. Outside Claude Code, you can use only the fields in the Agent Skills spec". Also "All fields are optional. Only description is recommended", so "name and description required" is true of the standard and of Codex, not of Claude Code. Word it "the standard requires".

Codex: same OpenAI page, "must include name and description"; tool settings go in a separate agents/openai.yaml (the page's file tree lists "agents/ openai.yaml").

Limit: "every tool accepts only these" is supported only for Claude Code (its page says outside Claude Code use only the spec fields). Say "extensions to the standard", not "no other tool accepts them".

### G3, slides 8 and 10: three levels and sizes

Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (Anthropic, undated, accessed 19 Nov 2026), verbatim:
- Level 1: "until a Skill is triggered, only its name and description occupy context."
- Level 2: "When you request something that matches a Skill's description, Claude reads SKILL.md from the filesystem using bash. Only then does this content enter the context window."
- Level 3: "Reference files load into context when read. Scripts run through bash, and only their output enters context."
- Table: "Level 1: Metadata, Always (at startup), ~100 tokens per Skill, name and description from YAML frontmatter"; "Level 2: Instructions, When Skill is triggered, Under 5k tokens, SKILL.md body"; "Level 3+: Resources, As needed, None until accessed".

Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (Anthropic, undated). Verbatim:
- "Keep the `SKILL.md` body under 500 lines for optimal performance." (advice, not a hard limit; repeated under Token budgets)
- description: "Maximum 1,024 characters"; name: "Maximum 64 characters".
- "Not every token in your Skill has an immediate cost. At startup, only the metadata (name and description) from all Skills is pre-loaded. ... once Claude loads it, every token competes with conversation history and other context."
- "The context window is a public good."

Caveat: the ~100 tokens covers name plus description together, per skill. The docs give no token figure for the description alone. The spec page also says metadata is about 100 tokens and SKILL.md under 500 lines.

### G4, slide 9: scripts stay outside the window

Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (Anthropic, undated). Verbatim: "When instructions mention executable scripts, Claude runs them through bash and receives only the output (the script code itself never enters context)." Also the Level 3 sentence above.

Second source, now fetched and verified: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (16 Oct 2025): "Claude can run this script without loading either the script or the PDF into context. And because code is deterministic, this workflow is consistent and repeatable."

Scope: "in Anthropic's skills" (code execution environment with bash). The script's output does enter the window; the slide must say so.

## 2. Refuted or unconfirmed

- G1 engineering quote join: refuted as one quote. "Instead of building fragmented, custom-designed agents ..." and "we need more composable, scalable, and portable ways ..." are different sentences in different paragraphs. Quote them separately.
- G1 VS Code quote: the finding's wording "enables portability across different AI agents" is not on the page I read. The page says "works across multiple AI agents". Use the latter. The claim holds.
- G1 Gemini CLI: "replaced by Antigravity CLI on 18 June 2026" and the page's "last updated 2026-04-30" not checked. Leave out. Support itself is confirmed from the page quote above.
- G1 VentureBeat (Microsoft, Cursor, Goose, Amp, OpenCode adoption; OpenAI mirror): not opened. Unconfirmed. Do not name Cursor, Goose, Amp or OpenCode.
- G1 agentskills.io client list: JavaScript-rendered, not retrieved. The full list of tools stays [verify].
- No vendor doc gives the date OpenAI or Google adopted skills. State none.
- Governance claims (foundations, memberships): not confirmed. Leave out.

## 3. For the speaker

- G7: Does slide 4 or 5 carry a philosophy line, such as "the right context at the right time"? The Introduction owns that rule. Which framing do you want, and does slide 5 repeat it?
- Slide 5 is "not too historical". Three points fit the sources: the issue of 2025, the launch (16 Oct 2025), the open standard (18 Dec 2025). Is a fourth point, "other providers document it", wanted, given it cannot name more than four vendors?
- Slide 7: should the evidence picture show the standard's two required fields only, or also name the Claude Code extras (invocation control, subagent execution)?

## 4. Screenshot candidates

- Slide 5, the issue of 2025: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (16 Oct 2025). Audience reads: the intro paragraph "Instead of building fragmented, custom-designed agents for each use case ...". It is the provider's own wording of the problem.
- Slide 5, the announcement: https://claude.com/blog/skills. Audience reads: "Skills are folders that include instructions, scripts, and resources that Claude can load when needed." and the 18 Dec update note above it.
- Slide 7, the standard: https://agentskills.io/specification, the Frontmatter table (name and description Yes, the rest No, with limits). Shows in one view that two fields are required.
- Slide 7, contrast (optional): https://code.claude.com/docs/en/skills, the Frontmatter reference table, the long list of fields.

## Not researched in this run

- G5 (slide 4): why skills came after MCP, in the provider's words. Over the research cap. Also needs a user decision: the outline says no MCP link on slides; ask whether the notes may say it.
- G6 (slides 4, 5): a real public example skill. Over the cap. Candidate for a later run: github.com/anthropics/skills (created 2025-09-22).
