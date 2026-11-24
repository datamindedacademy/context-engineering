~2 min. The same ticket. The answer is in the store's documents, so the obvious fix is to give the model the documents: paste every policy and every past case into the window. The exercise does exactly this: it adds them to the instructions.

[click] In the exercise data that is 44 policy pages, about 3,400 tokens, and about 200 past cases, about 22,000 tokens. Together about 25,000 tokens. That fits: a window holds far more. Size is not the problem here. (Exercise: `rag_exercises.md`, "What you get".)

[click] This is what the ticket needs: one passage of the returns policy, 30 days of delivery, tags attached. One passage in about 25,000 tokens. Right beside it sit pages that look alike: the size guide, which says a sweater that does not fit can go back but gives no time limit, and the holiday returns page, with its own deadline for orders placed before Christmas. Both are current and both are about returns; neither answers this ticket. The model has to pick the right passage out of all of it. (Exercise fixtures: `policies/size-guide.md`, `policies/holiday-returns.md`.) In the introduction you saw what happens when the window holds more than the step needs: the same model does worse, and the reply comes last, in the fullest window.

[click] And the cost does not stop at one call. Everything pasted in is read again on every turn, for every ticket, even a ticket about a late parcel. The past cases grow with every ticket the team closes: here one more lands on the pile. The policies change: the returns policy was last updated in January, and someone has to remember to update the pasted copy.

So pasting it all in buries the answer, is paid on every turn, and goes stale. The consultant from the introduction again: you asked one question about returns, and the assistant put the whole archive of rule binders and closed files in the folder.

Bridge: what we want is the opposite: only the passage this ticket needs, when it needs it.
