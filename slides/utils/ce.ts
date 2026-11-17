// Shared helpers for the Ce* components.

// Estimated width of a DM Sans string in px. Slightly generous on purpose:
// it decides if a label fits inside a box or a bar segment.
const NARROW = new Set(['i', 'l', 'j', 'I', '.', ',', ':', ';', '\'', '|', '!', '·'])
const MID = new Set(['f', 't', 'r', '(', ')', '-', '/', '"', ' '])
const WIDE = new Set(['m', 'w', 'M', 'W', '%', '@'])

// Estimated width of a JetBrains Mono string: every glyph is 0.6 em.
export function monoWidth(text: string, size = 30): number {
  return [...text].length * 0.6 * size
}

export function textWidth(text: string, size = 20, weight = 600): number {
  let em = 0
  for (const ch of text) {
    if (NARROW.has(ch)) em += 0.29
    else if (MID.has(ch)) em += 0.38
    else if (WIDE.has(ch)) em += 0.88
    else if (ch >= 'A' && ch <= 'Z') em += 0.7
    else if (ch >= '0' && ch <= '9') em += 0.6
    else em += 0.57
  }
  return em * size * (weight >= 700 ? 1.04 : 1)
}

export type Pt = [number, number]

// Shorten a polyline at its end by `gap` and return the line points plus a
// 10 x 10 triangle head that points along the last segment.
export function arrowGeometry(points: Pt[], gap = 4, head = 10) {
  const pts = points.map(p => [p[0], p[1]] as Pt)
  const n = pts.length
  const [x1, y1] = pts[n - 2]
  const [x2, y2] = pts[n - 1]
  const len = Math.hypot(x2 - x1, y2 - y1) || 1
  const ux = (x2 - x1) / len
  const uy = (y2 - y1) / len
  const tip: Pt = [x2 - ux * gap, y2 - uy * gap]
  const base: Pt = [tip[0] - ux * head, tip[1] - uy * head]
  const half = head / 2
  const headPts: Pt[] = [
    tip,
    [base[0] - uy * half, base[1] + ux * half],
    [base[0] + uy * half, base[1] - ux * half],
  ]
  pts[n - 1] = base
  return {
    line: pts.map(p => p.join(',')).join(' '),
    head: headPts.map(p => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' '),
  }
}

// Content kinds (design/ART-DIRECTION.md 3.2, Jewel). `other` is a merged
// part ("Fixed part", "Rest of the session"): it mixes kinds, so it is
// always faded. `free` is capacity: the track.
export const KIND_FILL: Record<string, string> = {
  instructions: 'var(--ce-kind-instructions)',
  tools: 'var(--ce-kind-tools)',
  skills: 'var(--ce-kind-skills)',
  user: 'var(--ce-kind-user)',
  results: 'var(--ce-kind-results)',
  chunks: 'var(--ce-kind-chunks)',
  history: 'var(--ce-kind-history)',
  other: 'var(--ce-faded)',
  free: 'var(--ce-track)',
}

// Label colour on each kind fill.
export const KIND_TEXT: Record<string, string> = {
  instructions: 'var(--ce-on-kind)',
  tools: 'var(--ce-on-kind)',
  skills: 'var(--ce-on-kind)',
  user: 'var(--ce-on-kind)',
  results: 'var(--ce-on-kind)',
  chunks: 'var(--ce-on-kind-chunks)',
  history: 'var(--ce-on-kind)',
  other: 'var(--ce-muted)',
  free: 'var(--ce-muted)',
}
