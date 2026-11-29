// Reload a slide in `npm run dev` when its speaker notes file changes.
// Notes live in <chapter>/notes/NN-slug.md, next to <chapter>/pages/NN-slug.md (see setup/preparser.ts).
// Slidev only watches the Markdown files it loads, so a change to a notes file touches its page,
// and Slidev reloads that page, which reads the notes file again.
import { existsSync, readdirSync, utimesSync } from 'node:fs'
import { basename, dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vite'

const root = dirname(fileURLToPath(import.meta.url))

export default defineConfig({
  plugins: [{
    name: 'notes-file-reload',
    configureServer(server) {
      // <chapter>/notes and <chapter>/extras/notes (slides that left the chapter flow)
      const dirs = readdirSync(root, { withFileTypes: true })
        .filter(d => d.isDirectory())
        .flatMap(d => [join(root, d.name, 'notes'), join(root, d.name, 'extras', 'notes')])
        .filter(existsSync)
      server.watcher.add(dirs)
      server.watcher.on('change', (file) => {
        if (basename(dirname(file)) !== 'notes' || !file.endsWith('.md')) return
        const page = join(dirname(dirname(file)), 'pages', basename(file))
        if (existsSync(page)) {
          const now = new Date()
          utimesSync(page, now, now)
        }
      })
    },
  }],
})
