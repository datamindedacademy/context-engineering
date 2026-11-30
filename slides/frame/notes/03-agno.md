~2 min. The exercises build the store's support agent with Agno, an open-source Python framework for agents. Every chapter has its own agent, in its own folder: agent.py, tools.py and instructions.md. https://docs.agno.com

Left: the two things you change most in the exercises, shortened from exercises/1-rag/tools.py and agent.py. On top, a tool: StoreTools is a Toolkit, a group of Python functions, here with one function, read_orders. Below it, the agent. Agent runs the loop: it calls the model, runs the tools the model asks for, appends their results, and calls the model again. The model is OpenAILike, which talks to any provider that speaks the OpenAI chat format; its settings come from exercises/.env. The real files have a few more lines (the model's address and key, a limit on tool calls); you do not change them.

Right: the words of this course, and where you find them in Agno. The first two rows of the table are in the code: system_message is the instructions, and tools holds the tools, here the toolkit above it.
The instructions are system_message, read from instructions.md. Agno adds nothing to it.
A tool is a Python function, or a Toolkit, a group of functions, such as StoreTools in tools.py. Agno turns the name, the type hints and the docstring into the tool definition: the docstring is the description the model reads. Change the docstring, and you change what the model knows about the tool.
The search of the RAG chapter is knowledge: a Knowledge over the index, and the model calls a tool named search_knowledge_base. From EX 4 on, the search is your own function, given to the agent as a tool like any other.
A skill is skills: a Skills object that loads the skill folders, each with its SKILL.md.
An MCP server is MCPTools, in the tools list. It starts the server, asks it for its tools and passes them to the model.
A subagent is an Agent inside a tool: the tool runs a second agent with its own instructions and tools, and returns its reply as the tool result.

Agno has more switches that add to the window: history, memory, the date. They are off until an exercise turns one on, so the model reads only what you put there. Run with --debug, or open the viewer, to see what each one adds.

Bridge: that is the agent. The first chapter gives it the store's documents: RAG.
