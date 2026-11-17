---
layout: default
outline: 7
label: 'How a skill loads'
clicks: 4
---

# Progressive disclosure

<figure class="ix-ev" style="width: 92%; margin: 0 auto">
  <div style="position: relative; overflow: hidden; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
    <img src="/images/skills/skill-levels.png" alt="Table of the three levels of a skill: level 1, SKILL.md metadata, always loaded, about 100 tokens; level 2, SKILL.md body, loaded when the skill triggers, under 5k tokens; level 3 and more, bundled files, loaded as needed, unlimited" style="border: none; border-radius: 0; box-shadow: none">
    <svg viewBox="0 0 2292 673" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%">
      <g v-for="(y, i) in [214, 340, 466]" :key="y">
        <rect v-if="$clicks === i + 1" x="66" :y="y" width="2160" height="118" rx="14" style="fill:none;stroke:#543edc;stroke-width:7"/>
      </g>
    </svg>
  </div>
  <figcaption>a model provider's engineering blog, 2025</figcaption>
</figure>

<div v-click="4" style="margin-top: 0.9rem; text-align: center">
  <span style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 26px; color: #543edc">20 skills installed: about 2,000 tokens until a task needs one</span>
</div>

<!--
S-09, S-11 (merged)
Progressive disclosure: show a short summary first and the detail only when it is needed. A skill does this in three levels.

[click] 1. Level 1, always: the name and description of every installed skill are in the window from the start. About 100 tokens per skill.

[click] 2. Level 2, when the task matches the description: the agent reads the body of SKILL.md. The overview says under 5,000 tokens.

[click] 3. Level 3, only when the instructions point to them: other files like FORMS.md, and scripts. A file that the agent does not read costs nothing.

[click] Why it saves the budget: only level 1 is a fixed cost. With 20 skills installed and none in use, the window holds 20 descriptions, about 2,000 tokens, instead of 20 procedures.
Anthropic compares it to a manual: "Like a well-organized manual that starts with a table of contents, then specific chapters, and finally a detailed appendix, skills let Claude load information only as needed." Because a file costs nothing until it is read, "the amount of context that can be bundled into a skill is effectively unbounded."
Verified on the overview page: "~100 tokens per Skill", "Under 5k tokens", "None until accessed". The engineering post has the same table as a figure; the slide shows that figure, with one ring per level. Its level 3 row says "unlimited*" for the tokens: there is no limit on what a skill can bundle, and a file costs nothing until it is read.
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Bridge: "Now follow one task through the three levels: fill in a PDF form."
-->
