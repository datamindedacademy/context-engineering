export const meta = {
  name: 'course-implement',
  description: 'Apply the review fixes per deck section, with the user decisions, one Opus agent per section',
  whenToUse: 'Step 5 of the course-rework skill, after the user decided on the review reports',
  phases: [{ title: 'Implement', model: 'opus' }],
}
// args: { repo, scratch, skill?, round?: 1, focus?: "the user's priorities", sections: [{ key, name, first, last, reports: [paths], decisions: "accepted swaps/merges/cuts, rejected suggestions", owns?: [component names] }] }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const OUT = `${args.scratch}/review/r${args.round || 1}`

const reports = await parallel(args.sections.map(s => () =>
  agent(`Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/brief-implement.md first. Your section: ${s.key} "${s.name}", outline slides ${s.first} to ${s.last}. Scratch folder for renders: ${OUT}/after-${s.key}-<n>, a new number each render.
Review reports: ${s.reports.join(', ')}.
User decisions: ${s.decisions || 'none beyond the reports'}${args.focus ? `\nThe user's priorities: ${args.focus}` : ''}${s.owns ? `\nYou own these shared components and may edit them: ${s.owns.join(', ')}` : '\nYou own no shared component.'}
Write your report to ${OUT}/${s.key}-impl.md.`,
    { label: `implement:${s.key}`, phase: 'Implement', model: 'opus' })))
return args.sections.map((s, i) => ({ section: s.key, report: `${OUT}/${s.key}-impl.md`, summary: reports[i] }))
