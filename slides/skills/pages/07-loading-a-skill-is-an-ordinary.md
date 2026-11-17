---
layout: default
outline: 7
label: 'How a skill loads'
clicks: 3
---

# Loading a skill is an ordinary file read

<div style="display: flex; gap: 2.2rem; align-items: flex-start; margin-top: 0.4rem">
  <figure class="ix-ev" style="width: 560px; margin: 0; flex: none">
    <div style="position: relative; overflow: hidden; width: 560px; height: 329px; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
      <img src="/images/skills/skill-context-window.png" alt="Anthropic's figure Skills and the context window, cropped to the conversation: the user asks Claude to fill out a PDF. Claude says it will use the PDF skill, calls Bash to cat /mnt/skills/pdf/SKILL.md, gets the contents, then calls Bash to cat forms.md and gets its contents." style="position: absolute; left: -298px; top: -275px; width: 1157px; max-width: none; border: none; border-radius: 0; box-shadow: none">
      <svg viewBox="425 392 799 470" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%">
        <rect v-if="$clicks === 1" x="522" y="572" width="700" height="134" rx="14" style="fill:none;stroke:#543edc;stroke-width:5"/>
        <rect v-if="$clicks === 2" x="522" y="714" width="700" height="142" rx="14" style="fill:none;stroke:#543edc;stroke-width:5"/>
      </svg>
    </div>
  </figure>
  <div style="flex: 1; padding-top: 1.6rem">
    <div v-click="1">
      <div class="ix-cap" :style="{ color: $clicks > 1 ? '#8a88a3' : '#543edc' }">A TOOL THAT RUNS CODE</div>
      <div style="font-size: 21px; line-height: 1.3; margin-top: 4px; transition: color 0.4s" :style="{ color: $clicks > 1 ? '#8a88a3' : '#080635' }">reads SKILL.md</div>
    </div>
    <div v-click="2" style="margin-top: 1.2rem">
      <div class="ix-cap" :style="{ color: $clicks > 2 ? '#8a88a3' : '#543edc' }">THEN</div>
      <div style="font-size: 21px; line-height: 1.3; margin-top: 4px; transition: color 0.4s" :style="{ color: $clicks > 2 ? '#8a88a3' : '#080635' }">follows the link to forms.md</div>
    </div>
    <div v-click="3" style="margin-top: 1.6rem">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 26px; line-height: 1.25; color: #543edc">A skill enters the window as a tool result.</div>
    </div>
  </div>
</div>

<p class="sm-src">Anthropic, Equipping agents for the real world with Agent Skills, 2025</p>

<!--
It shows a published skill for PDF files, a different skill from the trip planner's. A user asks the agent to fill out a PDF form.

[click] The agent uses a tool it already has, a tool that runs code, and reads SKILL.md with it; the command cat prints the file. The article: "Claude triggers the PDF skill by invoking a Bash tool to read the contents of pdf/SKILL.md".

[click] Then it follows a link in SKILL.md to a second file, forms.md, and reads that too: "Claude chooses to read the forms.md file bundled with the skill". SKILL.md was level 2; forms.md is level 3.

[click] A skill enters the window as a tool result. The figure is cropped to the conversation; at full size its text is too small to read from the back of the room. Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (figure: skills and the context window). The trip planner reads its own skill the same way, with the file tool it uses for trip.md: first SKILL.md, then itinerary-format.md. For a message that is no trip request, it reads neither file.
-->
