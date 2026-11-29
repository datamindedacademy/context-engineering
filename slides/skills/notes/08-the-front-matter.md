~2 min. The first lines of the real SKILL.md of the refund skill, as the exercise gives it to you.

[click] Between the two lines of three dashes is the front matter: a few fields in YAML at the top of the file. Say "front matter" for this part; the rest of the file is the body.

[click] The standard requires two fields. The name: a short id, at most 64 characters, lowercase letters, numbers and hyphens; here, refund, the name of its folder. And the description: at most 1,024 characters, and in the words of the specification it "describes what the skill does and when to use it" (https://agentskills.io/specification). Read this one aloud: "Use it when the customer writes the word refund or asks for money back." It says only when, and only in two phrases. The exercise gives you this description on purpose; Part 2 shows why it is not enough.

[click] The standard also allows a few optional fields: license, compatibility, metadata, and allowed-tools, which the specification marks as experimental. None of them changes when a skill loads.

[click] One coding agent adds fields of its own on top of the standard: for example who may start the skill, or running it in a separate agent. Its docs say it "extends the standard with additional features like invocation control, subagent execution, and dynamic context injection", and that outside it "you can use only the fields in the Agent Skills spec" (https://code.claude.com/docs/en/skills). Tell the standard's fields from one tool's extras: a skill that uses only name and description works in every tool that supports the standard.

Bridge: so the description is the line the model sees first. When does it see the rest?
