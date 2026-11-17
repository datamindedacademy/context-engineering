export const meta = {
  name: 'course-section-review',
  description: 'A Feynman (story) review and a visual review per deck section, in parallel',
  whenToUse: 'Step 4 of the course-rework skill; render every section first',
  phases: [{ title: 'Review', model: 'opus' }],
}
// args: { repo, scratch, skill?, round?: 1, sections: [{ key, name, first, last, render (folder of that section's PNGs) }], focus?: "the user's feedback that triggered this review" }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const OUT = `${args.scratch}/review/r${args.round || 1}`
const jobs = args.sections.flatMap(s => ['feynman', 'visual'].map(lens => ({ s, lens })))

const verdicts = await parallel(jobs.map(({ s, lens }) => () =>
  agent(`Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/brief-review.md first. Your section: ${s.key} "${s.name}", outline slides ${s.first} to ${s.last}. Your lens: ${lens}. Render: ${s.render}.${args.focus ? `\nThe user's feedback that triggered this review: ${args.focus}` : ''}
Write your report to ${OUT}/${s.key}-${lens}.md.`,
    { label: `${lens}:${s.key}`, phase: 'Review', model: 'opus' })))
return jobs.map((j, i) => ({ section: j.s.key, lens: j.lens, report: `${OUT}/${j.s.key}-${j.lens}.md`, verdict: verdicts[i] }))
