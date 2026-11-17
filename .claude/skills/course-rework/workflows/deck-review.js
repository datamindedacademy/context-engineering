export const meta = {
  name: 'course-deck-review',
  description: 'Whole-deck review: one consistency reviewer and one flow reviewer per half',
  whenToUse: 'Step 6 of the course-rework skill; render the full deck first',
  phases: [{ title: 'Review', model: 'opus' }],
}
// args: { repo, scratch, skill?, render (full-deck PNG folder), flowRanges: [[1, 38], [39, 65]], callbacks: "pictures that come back and where" }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const OUT = `${args.scratch}/deck-review`
const ctx = `Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/brief-deck-review.md first. Full-deck render: ${args.render}. Callbacks to check: ${args.callbacks || 'see the outline header'}.`
const jobs = [{ key: 'consistency', prompt: 'Your focus: consistency, the whole deck.' },
  ...args.flowRanges.map(([a, b]) => ({ key: `flow-${a}-${b}`, prompt: `Your focus: flow, slides ${a} to ${b}.` }))]

const reports = await parallel(jobs.map(j => () =>
  agent(`${ctx}\n${j.prompt}\nWrite your report to ${OUT}/${j.key}.md.`, { label: j.key, phase: 'Review', model: 'opus' })))
return jobs.map((j, i) => ({ focus: j.key, report: `${OUT}/${j.key}.md`, summary: reports[i] }))
