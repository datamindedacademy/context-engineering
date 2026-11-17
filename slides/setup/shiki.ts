import { defineShikiSetup } from '@slidev/types'

// The deck theme forces light mode, so the "dark" slot is never shown.
// `.ce` slides read the dark slot (see styles/index.css, section 9) to get a
// light theme with token colours that pass 4.5:1 on the code surface.
// All other slides keep the Slidev default light theme.
export default defineShikiSetup(() => {
  return {
    themes: {
      light: 'vitesse-light',
      dark: 'github-light-high-contrast',
    },
  }
})
