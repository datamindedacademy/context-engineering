~2 min. SKILL.md is a Markdown file with two parts.

[click] The front matter, between the two lines of dashes. The standard requires two fields. The name: lowercase letters, digits and hyphens, the same as the folder's name. The description: what the skill does and when to use it, in at most 1024 characters. The optional fields are a license, a compatibility note, metadata, and a list of allowed tools. Some agents add their own fields.

[click] The body: plain Markdown. No fixed format. You write the steps as you would explain them to a new colleague. The standard advises to keep it under 500 lines.

[click] A step can point to another file in the folder. Step 2 names a script, and the agent runs it. Step 4 names a reference, and the agent reads it only for a large item. That is how a skill holds more than one file's worth of text without all of it being read.

Source: https://agentskills.io/specification

Bridge: now, how does the agent get from a request to this file?
