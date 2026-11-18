For each paragraph of a skill, ask whether the model needs it and whether it is worth its tokens. The model already knows what an itinerary is, so the skill only needs to give it your format. A loaded skill shares the window with everything else, and the guide says: "The context window is a public good."

[click] Here is a verbose line. It explains what an itinerary is, then the flights, then the hotel. The model knew all of that.

[click] Here is the concise one, the format line the traveller typed into the first trip request: a table per day, the total at the bottom. It says only the one thing the model can't know: your format. The bars have the ratio of the guide's own pair of texts: about a hundred and fifty tokens for the verbose one, about fifty for the concise one. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. To find out what the model is missing, test the skill in a window that holds only the skill.
