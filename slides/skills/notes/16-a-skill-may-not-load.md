~2 min. The vacuum ticket from the rare cases: "The vacuum cleaner from order 5150 arrived with a cracked dust container. I want a refund." The vacuum cost 189 euro. Suppose that this time the broken-item skill does not load: the window holds only its description.

[click] On disk, step 6 of the skill says: refund amount above the refund limit, do not refund, and a colleague approves it. The limit is in the store's payments policy: support agents may refund up to 100 euro per ticket without approval (`exercises/store/fixtures/policies/payments.md`). But the step is on disk, not in the window. A skill may not load for several reasons. The description does not match the words of the ticket. With many skills, one coding agent cuts descriptions short so the whole list fits. After a long conversation, it may keep only the start of a skill it loaded earlier (https://code.claude.com/docs/en/skills). This description even names "cracked", so it loads most of the time. Most of the time is not every time.

[click] So the agent does what seems right and calls the refund tool for 189 euro. Nothing in the window says stop. This is the last point of the trade-off at the start of the chapter: a skill may not load.

[click] The store's refund tool checks the limit itself, in code. In the exercise it answers: "Refused: this ticket would refund 189.00 euro, above the limit of 100 euro per ticket. A team lead must approve it." (the store of the exercises, `exercises/store/__init__.py`, behind the actions server). That check holds on every ticket, with or without the skill, whatever the model read. The provider's docs give the same advice for its coding agent: when "Claude skipped a rule that must hold every time", move the rule into a hook: code that the harness runs by itself at a fixed moment, "whether or not Claude is following the skill" (https://code.claude.com/docs/en/skills).

Keep step 6 in the skill as well: it tells the agent what to say to the customer. But the check that must hold lives in code. The instructions are no fix for this either: the model reads them on every turn, and can still skip a step.

This is "do in code what needs no model" from the introduction: comparing an amount with a limit needs no model.

The runbook: it says never to refund more than 100 euro without approval. The till refuses it anyway.

Bridge: a skill can also hold the know-how to reach a system, as a CLI or an API. When is that enough, and when do you need a server?
