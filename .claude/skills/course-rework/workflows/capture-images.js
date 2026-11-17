export const meta = {
  name: 'course-capture-images',
  description: 'Screenshot and crop the incident pages the user picked, one agent per image',
  whenToUse: 'Step 2 of the course-rework skill, after the user picked screenshots',
  phases: [{ title: 'Capture', model: 'sonnet' }],
}
// args: { repo, skill?, items: [{ id, url, file (repo-relative, e.g. public/incidents/13-x.png), point (what the audience must read) }] }
const SKILL = args.skill || `${args.repo}/.claude/skills/course-rework`
const str = { type: 'string' }
const SHOT = { type: 'object', required: ['file', 'ok', 'url'], properties: { file: str, ok: { type: 'boolean' }, size: str, url: str, date: str, notes: str } }

const shots = await parallel(args.items.map(it => () =>
  agent(`Repo: ${args.repo}. Read ${SKILL}/references/rules.md and the "Image capture" part of ${SKILL}/references/brief-research.md. Capture ${it.url} to ${args.repo}/${it.file}. Your playwright-cli session id: ${it.id}. The audience must read: ${it.point}`,
    { label: `capture:${it.id}`, phase: 'Capture', schema: SHOT, model: 'sonnet' })))
return shots.filter(Boolean)
