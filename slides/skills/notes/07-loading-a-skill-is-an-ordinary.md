It shows a published skill for PDF files, a different skill from the trip planner's. A user asks the agent to fill out a PDF form.

[click] The agent uses a tool it already has, a tool that runs code, and reads SKILL.md with it; the command cat prints the file. The article: "Claude triggers the PDF skill by invoking a Bash tool to read the contents of pdf/SKILL.md".

[click] Then it follows a link in SKILL.md to a second file, forms.md, and reads that too: "Claude chooses to read the forms.md file bundled with the skill". SKILL.md was level 2; forms.md is level 3.

[click] A skill enters the window as a tool result. The figure is cropped to the conversation; at full size its text is too small to read from the back of the room. Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (figure: skills and the context window). The trip planner reads its own skill the same way, with the file tool it uses for trip.md: first SKILL.md, then itinerary-format.md. For a message that is no trip request, it reads neither file.
