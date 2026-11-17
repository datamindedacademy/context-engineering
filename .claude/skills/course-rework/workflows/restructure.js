export const meta = {
  name: 'course-restructure',
  description: 'Three competing stories for a course deck, merged by a judge into one proposal',
  whenToUse: 'Step 1 of the course-rework skill',
  phases: [{ title: 'Propose', model: 'opus' }, { title: 'Judge', model: 'opus' }],
}
// args: { repo, scratch, skill?, inputs: [paths], intent: "the user's words on what the course should achieve", angles?: [string] }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const OUT = `${args.scratch}/restructure`
const ANGLES = args.angles || [
  'learner first: start from what the audience already knows and add one idea at a time, in the order they need it',
  'story first: one running example and one question per section, built for tension and payoff, with callbacks',
  'cut first: the smallest deck that keeps the promise; everything else goes to the backups',
]
const ctx = `Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/brief-restructure.md first. Inputs: ${args.inputs.join(', ')}. What the user wants: ${args.intent}`

phase('Propose')
const proposals = (await parallel(ANGLES.map((a, i) => () =>
  agent(`${ctx}\nYou are proposer ${i + 1}. Your angle: ${a}\nWrite your proposal to ${OUT}/proposal-${i + 1}.md.`, { label: `propose:${i + 1}`, phase: 'Propose', model: 'opus' })
))).map((p, i) => p && `${OUT}/proposal-${i + 1}.md`).filter(Boolean)

phase('Judge')
return agent(`${ctx}\nYou are the judge. Proposals: ${proposals.join(', ')}. Write the merged story to ${OUT}/story.md.`, { label: 'judge', phase: 'Judge', model: 'opus' })
