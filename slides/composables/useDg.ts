// Click state and slide text for drawing components (components/dg/, components/<chapter>/).
// A page keeps its words in the frontmatter key `diagram:`; the component that draws the slide reads them as `t`.
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

export const INK = { navy: '#080635', violet: '#543edc', grey: '#b4b2c6', greyText: '#8a88a3', coral: '#c2412a' } as const
export type Tone = 'navy' | 'violet' | 'grey'

export function useDg() {
  const { $clicks, $frontmatter } = useSlideContext()
  const t = computed<Record<string, any>>(() => ($frontmatter as any)?.diagram ?? {})
  return {
    clicks: $clicks,
    t,
    /** this click is the current one: draw its part violet ("look here now") */
    now: (n: number) => $clicks.value === n,
    /** a later click has passed: draw its part grey ("said") */
    past: (n: number) => $clicks.value > n,
  }
}
