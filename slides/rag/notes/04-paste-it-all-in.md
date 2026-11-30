~2 min. The same ticket. The answer is in the store's documents, so the obvious fix is to give the model the documents: paste every policy and every past case into the window. The second exercise does exactly this: it adds them to the instructions.

[click] In the exercise data that is 44 policy pages, about 3,400 tokens, and about 200 past cases, about 28,000 tokens. In the viewer the instructions grow from about 220 tokens to about 31,000. That fits: a window holds far more. Size is not the problem here. (Exercise: `exercises/1-rag/README.md`, EX 2; sizes from `solutions/1-rag/NOTES.md`.)

[click] This is what the ticket needs: one passage of the returns policy, 30 days of delivery, tags attached. One passage in about 31,000 tokens. Right beside it sit pages that look alike: the old returns page from 2024, still in the documents, which says 14 days; the size guide, which says a sweater that does not fit can go back but gives no time limit; the holiday returns page, with its own deadline. All of them are about returns; only one answers this ticket. The model has to pick the right passage out of all of it. (Exercise data: `exercises/data/policies/returns.md`, `returns-2024.md`, `size-guide.md`, `holiday-returns.md`.) In the introduction you saw what happens when the window holds more than the step needs: the same model does worse, and the reply comes last, in the fullest window.

And the cost does not stop at one call. Everything pasted in is read again on every turn, for every ticket, even a ticket about a late parcel. The past cases grow with every ticket the team closes. The policies change: the returns policy changed in January, and someone has to remember to update the pasted copy.

So pasting it all in buries the answer, is paid on every turn, and goes stale. The consultant from the introduction again: you asked one question about returns, and the assistant put the whole archive of rule binders and closed files in the folder.

Bridge: what we want is the opposite: only the passage this ticket needs, when it needs it.
