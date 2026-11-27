~4 min. The four chapters each ended with a few questions that decide. Here they are side by side, with what to use instead and what each one costs. Read it per row: when it fits, when something cheaper does the job, and what you take on.

RAG fits many documents that change and are found by what they mean, such as the policies and the past cases. A short page that rarely changes goes in the prompt. An order number, a file name or a status needs a plain search: a query or a filter. And if you cannot keep an index current, let the agent search the live files itself, turn by turn. What it costs: the index, kept current every time a document changes; answers that are only as good as the search; and whoever writes a document that gets indexed writes into the agent's window.

[click] MCP fits a tool that other agents or apps share, a tool that must act as each signed-in user with that person's own rights, or an agent without a shell, such as a chat assistant. One agent with a shell, and a tool only it uses: a good CLI if one exists, otherwise a plain function in the agent's code. Many teams start with a function or a CLI and make it a server when a second agent needs it. What it costs: a server ships all its tools into the window, it is one more process to run, and it is code and content you must trust.

[click] Skills fit the steps that only some tickets need, in the team's own words. What every ticket needs stays in the instructions. A rule that must hold every time, such as the refund limit, goes in code, because a skill may not load. A step with one right answer, such as counting days, is a script. What it costs: one line per skill in the window on every turn, a load that depends on how well the description matches the ticket, and the whole body read on every load.

[click] Subagents fit side work that is big, heavy or parallel, when the main agent needs only the result and a brief can carry all the subagent needs. If the steps are fixed, write a workflow in code. A step of the reasoning chain stays in the main agent, and a small lookup is faster inline. What it costs: more tokens in total, because each subagent reads its way in from zero; a brief that can miss what the subagent needs; and a finding the main agent cannot check.

Most agents end up with more than one row: the support agent has a search, a few servers and a CLI, skills, and subagents for investigations.

[click] And one way to know if a choice was right, the habit from the Introduction: test it on your own tickets. Run the same set of real tickets before and after the change, and compare the replies, the tokens and the time. Keep a change only where it wins. [speaker: name the later course on agent evaluation]

Bridge: [speaker: the close of the course]
