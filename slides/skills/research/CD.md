# Research CD: Design a good one, When to use it or not (skills, slides 11 to 16)

Verifier run on 2026-11-19. All four URLs were opened with WebFetch and every quote below was found verbatim in the page text. None of the pages shows a publication date, except the engineering article (16 Oct 2025). Date lines say "undated, read 2026-11-19".

Sources used:
- BP = https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (Anthropic, Skill authoring best practices)
- OV = https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (Anthropic, Agent Skills overview)
- CC = https://code.claude.com/docs/en/skills (Anthropic, Claude Code docs, Extend Claude with skills)
- ENG = https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (Anthropic Engineering, 16 Oct 2025)

Scope caution for all: these are Anthropic's own rules for its products. Other providers that adopted the format may differ (64 and 1,024 character limits, the 1% listing budget, 500 lines). Say "the creators' guide" on the slide, not "all agents".

## 1. Confirmed

### G1, slide 11 (description)
- Claim for the notes: The description must say what the skill does and when to use it.
  - BP: "The `description` field makes Skill discovery possible and should include both what the Skill does and when to use it."
  - OV: "The `description` is what Claude matches your request against when determining whether to trigger the Skill, so it must say both what the Skill does and when to use it."
  - Publisher: Anthropic, Claude Platform docs. Date: undated, read 2026-11-19.
- Claim: Be specific and name the triggers. BP: "**Be specific and include key terms**. Include both what the Skill does and specific triggers/contexts for when to use it."
- Real contrast pair for the slide (BP, "Writing effective descriptions"):
  - Good: `Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.`
  - Vague: `Helps with documents`, `Processes data`, `Does stuff with files`.
  - This also closes part of G7 for slides 11 to 12: a real pair exists in the guide. Vendor names are not in it. The text can go on the slide word for word.
- Claim: Write the description in third person. BP (Warning box): "**Always write in third person**. The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems." Good: "Processes Excel files and generates reports". Avoid: "I can help you process Excel files".
- Claim: Limits. OV and BP both state: name "Maximum 64 characters", lowercase letters, numbers and hyphens only, no XML tags, reserved words `anthropic` and `claude` not allowed. Description "Must be non-empty", "Maximum 1,024 characters", "Cannot contain XML tags". Scope: Anthropic's platform rules.
- Claim: The description is how one skill is picked among many. BP: "The description is critical for skill selection: Claude uses it to choose the right Skill from potentially 100+ available Skills. Your description must provide enough detail for Claude to determine when to select this Skill, whereas the rest of `SKILL.md` provides the implementation details." "100+" is an example scale ("potentially"), not a limit.
- Claim: Only name and description sit in the window until a skill triggers. OV: "until a Skill is triggered, only its name and description occupy context." OV table: Level 1 Metadata, "Always (at startup)", "~100 tokens per Skill". The 100 tokens is Anthropic's own figure.
- Suggested citation line: Anthropic, Skill authoring best practices, 2025 [verify the year: page is undated; the engineering article of 2025 is the nearest dated source]. Safer: omit the year or write "Anthropic, Skill authoring best practices".
- Note: BP also says "Consider using gerund form" for names. That is a suggestion, not a rule.

### G2, slide 12 (body)
- Claim: Add only what the model lacks. BP: "Only add context Claude doesn't already have. Challenge each piece of information: 'Does Claude really need this explanation?' 'Can I assume Claude has this information?' 'Does this paragraph justify its token cost?'" Context line: "Default assumption: Claude is already very smart".
- Claim: A short body matters even though only the body is loaded after a match. BP: "being concise in `SKILL.md` still matters: once Claude loads it, every token competes with conversation history and other context."
- Claim: Size guideline. BP: "Keep the `SKILL.md` body under 500 lines for optimal performance." and "Split content into separate files when approaching this limit." Repeated under "Token budgets". A guideline, not a hard limit. OV table gives a second figure: Level 2 "Under 5k tokens".
- Claim: Keep references one level deep. BP: "Keep references one level deep from `SKILL.md`. All reference files should link directly from `SKILL.md` to ensure Claude reads complete files when needed." Reason: "When encountering nested references, Claude might use commands such as `head -100` to preview content rather than reading entire files, resulting in incomplete information."
- Claim: SKILL.md points to detail files. BP: "`SKILL.md` serves as an overview that points Claude to detailed materials as needed, like a table of contents in an onboarding guide." The outline says the "onboarding guide" comparison is not used on slides. Use the idea, not the phrase. Also: "For reference files longer than 100 lines, include a table of contents at the top."
- Claim: Unread reference files cost nothing. BP (Runtime environment): "No context penalty for large files: Reference files, data, or documentation don't consume context tokens until actually read." Example given: `reference/finance.md`, `sales.md`, `product.md`.
- Real contrast pair for the body: BP shows a "Concise" PDF snippet (about 50 tokens) against a "Too verbose" one (about 150 tokens) that explains what a PDF is. Both are Anthropic's token estimates.
- Citation line: Anthropic, Skill authoring best practices.

### G3, slide 13 (fresh agent)
- Claim: Build evaluations first. BP: "**Create evaluations BEFORE writing extensive documentation.** This ensures your Skill solves real problems rather than documenting imagined ones."
- Claim: Start from where the agent struggles. BP step 1: "**Identify gaps:** Run Claude on representative tasks without a Skill. Document specific failures or missing context." Then: "Build three scenarios that test these gaps", "Establish baseline", "Write minimal instructions: Create just enough content to address the gaps and pass evaluations", "Iterate". ENG, bullet "Start with evaluation": "Identify specific gaps in your agents' capabilities by running them on representative tasks" (16 Oct 2025; the fetch tool limits long quotes, the bullet text is longer).
- Claim: No built-in runner. BP: "There is not currently a built-in way to run these evaluations. You can create your own evaluation system. Evaluations are your source of truth for measuring Skill effectiveness." Note: this wording is of the page as read today. CC now describes a skill-creator plugin that runs test cases in isolated subagents with a clean context, grading and benchmarks (section "Evaluating skill output quality" at the end of the "Create skills" part). The notes may say "tools to run evals exist; the guide's own point is: you own the evaluation". Do not say "there is no tool".
- Claim: Fresh-agent test. BP: "Work with one instance of Claude ('Claude A') to create a Skill that is used by other instances ('Claude B'). Claude A helps you design and refine instructions, whereas Claude B tests them in real tasks." Step 6: "Use the Skill with Claude B (a fresh instance with the Skill loaded) on related use cases. Observe whether Claude B finds the right information, applies rules correctly, and handles the task successfully." Step 7: "If Claude B struggles or misses something, return to Claude A with specifics".
- Claim: Give it real tasks. BP: "Give Claude B (with the Skill loaded) actual tasks, not test scenarios." and "Note where it struggles, succeeds, or makes unexpected choices."
- Claim: What to watch when it navigates the skill (BP, "Observe how Claude navigates Skills"): "Unexpected exploration paths", "Missed connections", "Overreliance on certain sections" ("consider whether that content should be in the main `SKILL.md` instead"), "Ignored content" ("it might be unnecessary or poorly signaled"). Then: "Iterate based on these observations rather than assumptions."
- Claim: Checklist. BP: "At least three evaluations created", "Tested with Haiku, Sonnet, and Opus". Model names stay in the notes or citation only.
- ENG also: "Monitor how Claude uses your skill in real scenarios and iterate based on observations" and "ask Claude to capture its successful approaches and common mistakes into reusable context and code within a skill."
- Citation line: Anthropic, Skill authoring best practices; Anthropic Engineering, Equipping agents for the real world with Agent Skills, 2025 (16 Oct 2025).

### G4, slide 16 (the skill may not load; security)
- Claim: Claude picks a skill from its description, so a skill loads only when the description matches. OV: "Claude loads this metadata at startup and includes it in the system prompt. The `description` is what Claude matches your request against when determining whether to trigger the Skill". BP: "At startup, only the metadata (name and description) from all Skills is pre-loaded. Claude reads `SKILL.md` only when the Skill becomes relevant".
- Claim: A skill can fail to trigger; the official fix list. CC, Troubleshooting, "Skill not triggering": "If Claude doesn't use your skill when expected: 1. Check the description includes keywords users would naturally say 2. Verify the skill appears in `What skills are available?` 3. Try rephrasing your request to match the description more closely 4. Invoke it directly with `/skill-name` if the skill is user-invocable". Also "Skill triggers too often": "Make the description more specific". The word "undertriggering" does not appear in the docs; use "does not trigger".
- Claim: With many skills, descriptions can be cut. CC, "Skill descriptions are cut short": "The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window." Each entry's combined text "is capped at 1,536 characters regardless of budget". Scope: Claude Code only. (The earlier 1% and 1,536 figures are confirmed; the first fetch pass missed them only because the page was cut at 100,000 characters.)
- Claim: A rule that must hold every time does not belong in a skill. CC, "Claude stops following a skill": "**Claude skipped a rule that must hold every time**: move the rule into a hook. Claude Code runs a hook every time its event occurs, such as before each file edit, whether or not Claude is following the skill." Also: Claude Code "doesn't re-read the file on later turns", and after compaction "can keep only the start of an invoked skill". This supports the slide 16 headline and gives it a second point (a skill can load and then be dropped). Scope: Claude Code.
- Claim, security. OV, "Security considerations": "Use Skills only from trusted sources: those you created yourself or obtained from Anthropic. Skills give Claude new capabilities through instructions and code, which also means a malicious Skill can direct Claude to call tools or run code in ways that don't match the Skill's stated purpose." Warning box: "If you must use a Skill from an untrusted or unknown source, exercise extreme caution and thoroughly audit it before use. Depending on what access Claude has when running the Skill, malicious Skills could lead to data exfiltration, unauthorized system access, or other security risks." Also: "Review all files bundled in the Skill: `SKILL.md`, scripts, images, and other resources", and "Treat like installing software".
- Claim: In Claude Code a skill's code has the user's reach. OV, Runtime constraints: "Claude Code: Full network access: Skills have the same network access as any other program on the user's computer." (This sentence is confirmed. The "skill runs with your access" wording in the notes is therefore supported for Claude Code only. On the API, OV says "No network access".)
- Claim: A repository skill can widen its own rights. CC, "Pre-approve tools for a skill": "A skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository before you run Claude Code there."
- Suggested notes sentence (one, per the outline): "A skill can bring code, and in a coding agent that code has your access. The provider's own advice: use skills you wrote or got from the provider, and audit any other skill before use."
- Citation line: Anthropic, Agent Skills overview; Anthropic, Claude Code docs, Extend Claude with skills.

## 2. Refuted or unconfirmed

- None of the 34 quotes was refuted. Corrections of scope and tone:
  - G1 "date: undated" is right. The citation year must stay [verify] or be dropped. Do not invent 2025 for the platform pages.
  - G1 "Claude uses it to choose from potentially 100+ Skills": "100+" is an example, not a count of what loads. Do not write "100 skills load at start".
  - G3 note "Anthropic gives no built-in tool to run skill evaluations": true for BP as read, but CC now lists a skill-creator plugin that does run evals (test cases, isolated subagent runs, grading, benchmark). Say so in the notes if the speaker mentions tools.
  - G3 ENG quotes are short excerpts of longer bullets. They match the page. Full bullet text was not fetched in whole (fetch tool quote limit). Date 16 Oct 2025 confirmed on the page.
  - The outline header cites https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills. The page that loaded is under /engineering/. Use the /engineering/ URL in the notes; fix the header URL (list for coordinator).
  - G4: "undertriggering" is not an official term. Use "the skill does not trigger".
  - G4: "Skills run with your access" holds for Claude Code only (OV runtime constraints). In the API the sandbox has no network access. Say "in a coding agent".

## 3. For the speaker

- G8 (slide 13): Which later course covers evaluation in depth? The notes cannot say "a later course" without a name.
- G9 (slides 11 to 16): The new request says the chapter order should shape the subsection (it comes after MCP). The outline header says no link to MCP on the slides (user decision). How far may slides 14 and 16 link to MCP? Suggested split: slide 14 notes only: "MCP gives the agent access to a system; a skill gives it the procedure." No official source was checked for this sentence, so it stays an unsourced framing until the speaker accepts it. The coordinator must ask the user.
- G7 partly open: the guide gives a real vague-against-specific pair and a verbose-against-concise snippet (see G1, G2). A published skill from the official skills repository (github.com/anthropics/skills) with its real description was not fetched in this run.

## 4. Screenshot candidates

- Slide 11 or 12 evidence card (rules phrased as the creators' tips), if the user wants one:
  - URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, section "Writing effective descriptions".
  - Audience must read: the good PDF description and the three vague ones ("Helps with documents", "Processes data", "Does stuff with files").
  - Why it lands: it is the creators' own contrast, unedited. The page has no date, so the card needs the URL in the notes and a generic label under it.
- Slide 16 evidence card (security):
  - URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, section "Security considerations", the Warning box.
  - Audience must read: "Use Skills only from trusted sources" and "malicious Skills could lead to data exfiltration, unauthorized system access".
  - Why it lands: the provider itself states the risk. It needs no incident.
- Slide 16 (descriptions cut short), optional: https://code.claude.com/docs/en/skills, section "Skill descriptions are cut short". Read: "drops some descriptions ... which removes the keywords Claude needs to match your request". Why it lands: a skill can fail to load with no error.

## Not researched in this run (over the research cap)

- G5 (slide 15): scripts, outputs only in the window, degrees of freedom. Note for the coordinator: the pages read here already hold the wording. OV: "When Claude runs `validate_form.py`, the script's code never loads into the context window. Only its output (such as "Validation passed" or a specific error message) consumes tokens". BP "Set appropriate degrees of freedom": high freedom (text), medium (pseudocode or scripts with parameters), low freedom (specific scripts, "Operations are fragile and error-prone", "Consistency is critical"), and "Prefer scripts for deterministic operations". A researcher can paste these after a short check.
- G6 (slide 14): where know-how belongs (always-on instructions against a skill; skills against tools). Not checked. OV has one related line: "Unlike prompts (conversation-level instructions for one-off tasks), Skills load on demand, so you don't have to repeat the same guidance across conversations."
- G7 (slides 11, 12): a published skill from the official repository.
- G10 (slide 16): a real incident of a skill that did not trigger, or a malicious skill write-up.
