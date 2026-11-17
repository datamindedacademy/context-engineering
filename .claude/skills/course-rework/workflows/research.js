export const meta = {
  name: 'course-research',
  description: 'Find source gaps per deck section, research them in parallel and refute-check every finding',
  whenToUse: 'Step 2 of the course-rework skill',
  phases: [{ title: 'Gaps', model: 'sonnet' }, { title: 'Research', model: 'sonnet' }, { title: 'Verify', model: 'sonnet' }],
}
// args: { repo, scratch, skill?, sections: [{ key, name, first, last }], maxGaps?: 6 }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const MAX = args.maxGaps || 6
const ctx = s => `Repo: ${args.repo}. Read ${SKILL}/references/rules.md and ${SKILL}/references/brief-research.md first. Your section: ${s.key} "${s.name}", outline slides ${s.first} to ${s.last}.`

const str = { type: 'string' }
const GAPS = { type: 'object', required: ['gaps'], properties: { gaps: { type: 'array', items: { type: 'object',
  required: ['id', 'slides', 'kind', 'need', 'researchable'],
  properties: { id: str, slides: str, kind: { type: 'string', enum: ['claim', 'incident', 'example'] }, need: str, current: str, researchable: { type: 'boolean' }, why_not: str } } } } }
const FINDINGS = { type: 'object', required: ['status', 'findings'], properties: {
  status: { type: 'string', enum: ['found', 'partial', 'none'] },
  findings: { type: 'array', items: { type: 'object', required: ['claim', 'quote', 'url'], properties: { claim: str, quote: str, url: str, publisher: str, date: str } } },
  screenshots: { type: 'array', items: { type: 'object', required: ['url', 'read'], properties: { url: str, read: str, why: str } } },
  note: str } }
const num = { type: 'number' }
const RESULT = { type: 'object', required: ['file', 'confirmed', 'refuted', 'speaker', 'screenshots', 'summary'],
  properties: { file: str, confirmed: num, refuted: num, speaker: num, screenshots: num, summary: str } }

const results = await pipeline(args.sections,
  s => agent(`${ctx(s)}\nYou are the gap finder. Return the gaps, worst first.`, { label: `gaps:${s.key}`, phase: 'Gaps', schema: GAPS, model: 'sonnet' }),
  (g, s) => {
    const todo = g.gaps.filter(x => x.researchable)
    const over = todo.slice(MAX)
    if (over.length) log(`${s.key}: researching ${MAX} of ${todo.length} gaps; not researched: ${over.map(x => x.id).join(', ')}`)
    return parallel(todo.slice(0, MAX).map(gap => () =>
      agent(`${ctx(s)}\nYou are a researcher. Your gap (slides ${gap.slides}, ${gap.kind}): ${gap.need}\nWhat the outline says now: ${gap.current || '(nothing)'}`,
        { label: `research:${s.key}:${gap.id}`, phase: 'Research', schema: FINDINGS, model: 'sonnet' })
        .then(r => r && { gap, ...r })))
      .then(rs => ({ researched: rs.filter(Boolean), speaker: g.gaps.filter(x => !x.researchable), over }))
  },
  (r, s) => agent(`${ctx(s)}\nYou are the verifier. Write the research file to ${args.scratch}/research/${s.key}.md.
Findings to refute: ${JSON.stringify(r.researched)}
Speaker-only gaps (list under "For the speaker"): ${JSON.stringify(r.speaker)}
Gaps over the research cap (list them at the end as "Not researched in this run"): ${JSON.stringify(r.over)}`,
    { label: `verify:${s.key}`, phase: 'Verify', schema: RESULT, model: 'sonnet' }),
)
return results.filter(Boolean)
