# Research E: an MCP server or a skill with a CLI or an API (slide 17)

Checked 24 November 2026 (feedback round 2). Method: each page fetched and the quote read on the page. The question: a skill whose SKILL.md tells the agent which CLI commands or API calls to run reaches the same service as an MCP server. What does each cost and give?

The MCP chapter (`parts/05-mcp.md`, Part 3 "MCP or not") already compares an MCP server with a CLI ("A CLI reaches the same system through a shell", "Three questions decide if a tool needs a server"): up front, output, who it acts as, the need for a shell, the 13.7K vs 225 tokens of Mario Zechner, the Scale AI benchmark. The slide here adds the skill's side and does not repeat those numbers on the slide.

## 1. Confirmed

### Tool definitions in the window up front vs one line per skill

- Anthropic Engineering, "Code execution with MCP: Building more efficient agents" (4 Nov 2025), https://www.anthropic.com/engineering/code-execution-with-mcp: "Most MCP clients load all tool definitions upfront directly into context". "Tool descriptions occupy more context window space, increasing response time and costs."
- Agent Skills, "How to add skills support to your agent", https://agentskills.io/client-implementation/adding-skills-support: "Each skill adds roughly 50-100 tokens to the catalog." Tier table: catalog at session start, ~50-100 tokens per skill; instructions when the skill is activated, <5000 tokens recommended.
- Anthropic, Agent Skills overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview: level 1 metadata "~100 tokens per Skill"; "until a Skill is triggered, only its name and description occupy context."
- Caveat: tool search (MCP chapter, "Load tool definitions when the task needs them") also defers definitions where the host supports it. Say "most MCP clients", not "every".

### A skill that runs a CLI or calls an API needs a shell (and network)

- Simon Willison, "Claude Skills are awesome, maybe a bigger deal than MCP" (16 Oct 2025), https://simonwillison.net/2025/Oct/16/claude-skills/: "The skills mechanism is entirely dependent on the model having access to a filesystem".
- Anthropic, Agent Skills overview (URL above): "Skills run in a code execution environment where Claude has filesystem access, bash commands, and code execution capabilities." On the Claude API: "No network access: Skills cannot make external API calls or access the internet." On claude.ai: "Depending on user/admin settings, Skills might have full, partial, or no network access." In Claude Code: "Skills have the same network access as any other program on the user's computer."
- agentskills.io (URL above): a client without file access can still load skills through "a dedicated tool" or by injecting content into the prompt. So the instructions of a skill can work without a shell; running a CLI or a script cannot.
- Code execution with MCP (URL above): running agent code "add[s] operational overhead and security considerations that direct tool calls avoid" (quote: "These infrastructure requirements add operational overhead and security considerations that direct tool calls avoid.").

### Sign-in and access control

- MCP specification 2025-06-18, Authorization, https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization: "Authorization is OPTIONAL for MCP implementations." "Implementations using an HTTP-based transport SHOULD conform to this specification." "Implementations using an STDIO transport SHOULD NOT follow this specification, and instead retrieve credentials from the environment." Based on OAuth 2.1; the client makes requests "on behalf of a resource owner".
- So a remote server can sign in each user (OAuth); a local server, like a CLI, uses the credentials on the machine. The MCP chapter's notes say the same ("Acts as whoever runs the shell").
- MCP specification, Tools, https://modelcontextprotocol.io/specification/2025-06-18/server/tools: "there SHOULD always be a human in the loop with the ability to deny tool invocations"; servers "MUST ... Implement proper access controls".

### Structured results vs text

- MCP specification, Tools (URL above): "Structured content is returned as a JSON object in the structuredContent field of a result." "Tools may also provide an output schema for validation of structured results." "Servers MUST provide structured results that conform to this schema."
- A CLI returns text; many CLIs offer JSON output, and the shell can filter output before it enters the window (MCP chapter notes, `| grep`, jq, head). Notes only, not on the slide.

### Models already know common CLIs

- Willison (URL above): "LLMs know how to call cli-tool --help, which means you don't have to spend many tokens describing how to use them". "Almost everything I might achieve with an MCP can be handled by a CLI tool instead."
- Mario Zechner, "What if you don't need MCP at all?" (2 Nov 2025), https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/: "This efficiency comes from the fact that models know how to write code and use Bash." Playwright MCP "has 21 tools using 13.7k tokens"; his CLI README "225 tokens" (already in the MCP chapter). Downside he names: "You will have to come up with a structure for how you build and maintain those tools yourself."

### Maintenance and trust

- Willison: "Skills are Markdown with a tiny bit of YAML metadata and some optional scripts".
- MCP chapter, "Three questions": a server costs "all its tools in the window", "a process to run", "code and content you trust".
- Anthropic, Agent Skills overview, security considerations: "Use Skills only from trusted sources"; "a malicious Skill can direct Claude to call tools or run code in ways that don't match the Skill's stated purpose."

### They combine

- Anthropic, "Skills explained" (5 Mar 2026), https://claude.com/blog/skills-explained: "MCP connects Claude to data; Skills teach Claude what to do with that data." "Use both together: MCP for connectivity, Skills for procedural knowledge."
- Anthropic Engineering, "Equipping agents for the real world with Agent Skills" (16 Oct 2025), https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills: "We'll also explore how Skills can complement Model Context Protocol (MCP) servers by teaching agents more complex workflows" (involving external tools and software).

## 2. What the slide says, and why

| Row | MCP server | Skill + CLI or API | Wins | Source |
| --- | --- | --- | --- | --- |
| In the window | all tool definitions | one line per skill | skill | code-execution-with-mcp; agentskills.io |
| To set up | a server to run and connect | a SKILL.md and the CLI | skill | MCP chapter; Willison |
| Works in | any client, also a chat app | agents with a shell | server | Willison; Agent Skills overview (no network on the API) |
| Signs in as | each user | the keys on the machine | server | MCP Authorization spec (OAuth 2.1, HTTP transports) |

Takeaway: "A shell and one set of keys? A skill with a CLI is enough." The MCP chapter's third question (several agents or apps share the tool) and structured results stay in the notes.

## 3. Not used

- "MCP uses 4 to 32 times more tokens than a CLI": vendor benchmarks (the MCP chapter's notes warn against them).
- No number on the slide, so no citation line.
