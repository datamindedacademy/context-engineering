export const meta = {
  name: 'course-write-slides',
  description: 'Per section: write slides from the outline, Feynman and visual review, then fix',
  whenToUse: 'Step 3 of the course-rework skill',
  phases: [{ title: 'Write', model: 'opus' }, { title: 'Review', model: 'opus' }, { title: 'Fix', model: 'opus' }],
}
// args: { repo, scratch, skill?, sections: [{ key, name, first, last, research?: path, owns?: [component names] }] }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const OUT = `${args.scratch}/write`
const ctx = (s, brief) => `Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/${brief} first. Your section: ${s.key} "${s.name}", outline slides ${s.first} to ${s.last}. Scratch folder for renders: ${OUT}/${s.key}-<n>, a new number each render.`
const renderOf = (text, s) => ((text || '').match(/RENDER:\s*(\S+)/) || [])[1] || `${OUT}/${s.key}-1`

const results = await pipeline(args.sections,
  s => agent(`${ctx(s, 'brief-slides.md')}${s.research ? `\nResearch file for your section: ${s.research}` : ''}${s.owns ? `\nYou own these shared components and may edit them: ${s.owns.join(', ')}` : ''}`,
    { label: `write:${s.key}`, phase: 'Write', model: 'opus' }),
  (written, s) => {
    const render = renderOf(written, s)
    return parallel(['feynman', 'visual'].map(lens => () =>
      agent(`${ctx(s, 'brief-review.md')}\nYour lens: ${lens}. Render of your section: ${render}. Write your report to ${OUT}/${s.key}-${lens}.md.`,
        { label: `review:${s.key}:${lens}`, phase: 'Review', model: 'opus' })))
      .then(() => render)
  },
  (render, s) => agent(`${ctx(s, 'brief-implement.md')}
Review reports: ${OUT}/${s.key}-feynman.md and ${OUT}/${s.key}-visual.md (render they looked at: ${render}).
User decisions: none yet. Apply fixes within your slides; don't merge, swap or cut slides, propose those in your report instead.${s.owns ? `\nYou own these shared components: ${s.owns.join(', ')}` : ''}
Write your report to ${OUT}/${s.key}-fix.md.`,
    { label: `fix:${s.key}`, phase: 'Fix', model: 'opus' }),
)
return results.map((r, i) => ({ section: args.sections[i].key, report: r ? `${OUT}/${args.sections[i].key}-fix.md` : null, summary: r }))
