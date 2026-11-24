// Speaker notes in their own file.
// A page names its notes file in the frontmatter, relative to the slides/ folder:
//   notes: rag/notes/09-keep-only-the-relevant-passages.md
// The file holds the notes as plain Markdown (no <!-- --> around them), with [click] markers as usual.
// The file wins over an inline <!-- --> comment. A missing file is an error, so a typo can't silently drop the notes.
import { readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { definePreparserSetup } from '@slidev/types'

export default definePreparserSetup(({ filepath }) => {
  const root = dirname(filepath)
  return [{
    name: 'notes-file',
    async transformNote(note, frontmatter) {
      const file = frontmatter?.notes
      if (typeof file !== 'string') return note
      try {
        return readFileSync(resolve(root, file), 'utf8').trim()
      }
      catch {
        throw new Error(`Speaker notes file not found: ${file} (frontmatter "notes:", relative to ${root})`)
      }
    },
  }]
})
