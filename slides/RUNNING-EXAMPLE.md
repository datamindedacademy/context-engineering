# Running example: the support agent

One agent appears in every chapter and in every exercise. Each chapter opens with a problem that this agent has, and the chapter's context engineering method solves it.

The example is hypothetical. The store, its rules and its systems are invented.

## The store

A large online store. It sells everyday goods (electronics, home, clothing), ships them, and takes them back. The store has no name for now.

## The agent

The store's customer support agent. Customers write to support when something goes wrong with an order: a broken item, a missing item, a late parcel, a wrong charge, a return.

For each ticket, the agent:

1. Reads what the customer wrote.
2. Finds the facts of the order.
3. Applies the store's rules.
4. Takes the actions those rules allow (a return label, a refund, a replacement).
5. Writes the reply.

The people:

- **The builder** is a data engineer who builds the agent.
- **The support team** owns the store's rules and the procedures for each kind of issue. They decide how a case is handled; the builder makes the agent do it.
- **The customer** writes the ticket and reads the reply. The customer never sees the agent's context.

The agent starts as a bare loop with one tool that reads the customer's orders. It gets one new capability per chapter, and it keeps what it got in earlier chapters.

## Terms

**General terms**

| Term | Meaning |
| --- | --- |
| model | The LLM. |
| harness | The software around the model. It runs the loop and executes tools. |
| agent | Model plus harness. |
| tool | A function the model can ask the harness to run. |
| tool result | What a tool returns. It enters the context window. |
| context window | The fixed-size input of the model. |
| context | The content that is in the context window at one step. |
| budget | The context window seen as a limited resource. Never money. |
| instructions | The text the builder puts at the start of every context: what some call the system prompt. |

**Terms of the example**

| Term | Meaning |
| --- | --- |
| the store | The online store. |
| customer | The person who writes to support. |
| ticket | The customer's message that starts a task. |
| reply | The agent's answer to the customer. |
| resolution | The reply plus the actions the agent took. |
| order history | All past orders of the customer. Large. |
| case notes | A file where the agent writes the facts it found, its decisions and the open points during a ticket. Every closed ticket leaves its case notes. |
| past cases | The case notes and replies of closed tickets. They grow with every ticket. |
| policies | The store's written rules: returns, shipping, refunds, warranty, the help center articles. Many pages; the support team updates them often. |
| systems | The store's internal software that the agent reaches: orders, shipping, payments, returns. |
| procedure | The support team's fixed steps for one kind of issue, and the format of the reply. |
| finding | What a subagent returns: what it found and what it proposes, in a few lines. |

**Policies and procedures are different things.** A policy says what the store allows. A procedure says how the team handles one kind of case, step by step. RAG brings in policies. Skills bring in procedures.

## The chain of problems

Each chapter starts from the agent as the previous chapter left it. Its problem is the one that the previous method did not solve.

| Chapter | The agent has | Problem | Obvious fix, and why it fails | Method | Still wrong at the end |
| --- | --- | --- | --- | --- | --- |
| Introduction | A bare loop and one tool that reads the orders | The tool returns the whole order history; the agent needs one order. Many turns later, all of it is still in the window. | Give it everything: more in the window makes the answers worse. | The window as a budget. Keep only what the step needs (load it just in time). Write the case notes (write outside). | The agent answers from what models know about stores in general, not from this store's rules. |
| RAG | Plus the case notes | The answer to a rule question is in the policies, and the answer to "how did we handle this before?" is in the past cases. The model has seen neither. | Paste the policies into the instructions: they do not fit, and they change. | Retrieval over the policies and the past cases, as a tool that returns only the relevant passages, each with its source. | The agent knows the rule but not the facts of the order, and it cannot act. |
| MCP | Plus the search over the policies and past cases | The facts and the actions are in the systems. | Write glue code for each system, in each agent: every system needs its own, and the tool definitions fill the window before the ticket arrives. | The systems as MCP servers. | The agent can do everything, and does it its own way: it skips checks, and each reply has a different form. |
| Skills | Plus the systems | The support team's procedures. Typed into each request, they change each time. Moved into the instructions, they grow with every kind of issue, and every turn reads all of them. | Put every procedure in the instructions: see the problem. | One skill per procedure, loaded when a ticket needs it. Exact steps are scripts in the skill. | A ticket with several issues puts several investigations, and all their tool results, in one window. |
| Subagents | Plus the skills | The window fills with the raw results of each investigation, and the agent mixes up which fact belongs to which issue. | Do the investigations one after the other in the same window: the raw results of each stay in it. | One subagent per investigation, each in its own window. Each returns a finding; the main agent combines them into one resolution. | (End of the course.) |

## The exercises

The exercises use the same agent as the slides, in the chapter order: RAG, then MCP, then Skills, then Subagents. The owner of each chapter chooses what its exercise is.
