Loading it just in time fills a gap. The model doesn't know your data, and its training stopped at some date. For the trip planner, your data is the traveller's own travel documents: passport and visa papers, saved guides, and the trip files and itineraries of past trips. The goal is to let the agent use them, and it can only use what is in the window.

[click] Putting all of them in up front fills the window, and more to read gives worse answers.

[click] Instead, when a step in the task needs something, the agent calls a tool to look for it. Sometimes it knows where to look, like a file path. Often it doesn't, so it searches the documents.

[click] Only the few pieces that match come into the window, at the step that needs them, and the rest stays outside. On the desk, this is the filing cabinet next to it: a folder comes out only when the job needs it, and the desk stays far from full. One model provider describes agents that keep lightweight identifiers, like file paths, stored queries and web links, and use them to load data into the window at runtime. Later in the course you will meet one way to do this when the documents are many.

[click] In return, the agent has to know where the data is, and when to look. The same provider warns that without proper guidance, an agent can fail to identify key information. The labels on the drawers handle that, and they come in the last part of this chapter. This move brings things in. The other three deal with what piles up.
