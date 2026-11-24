#!/usr/bin/env bash
# Render slides/introduction/pages/NN-*.md for outline slides FIRST..LAST to PNGs, one per click state.
# Usage (from anywhere): [CHAPTER=skills|rag] render_pages.sh FIRST LAST OUTDIR   (OUTDIR absolute; CHAPTER defaults to introduction)
# Renders run one at a time (a lock folder), so section agents can call this in parallel.
set -euo pipefail
first=$1 last=$2 out=$3 ch=${CHAPTER:-introduction}
cd "$(dirname "$0")/../../../../slides"
deck=".render-$ch-$first-$last.md"
find .render.lock -maxdepth 0 -mmin +6 -exec rmdir {} \; 2>/dev/null || true
until mkdir .render.lock 2>/dev/null; do sleep 3; done
trap 'rm -f "$deck"; rmdir .render.lock' EXIT
mkdir -p "$out"; rm -f "$deck"
head='theme: "dataminded"\ntitle: "render"\nfonts: {"serif":"El Messiri","sans":"DM Sans"}\n'
for n in $(seq "$first" "$last"); do
  page=$(ls $ch/pages/$(printf %02d "$n")-*.md 2>/dev/null | head -1) || true
  [ -n "$page" ] && printf -- "---\n${head}src: ./%s\n---\n\n" "$page" >> "$deck" && head=""
done
[ -f "$deck" ] || { echo "No pages found for $first-$last"; exit 1; }
npx slidev export "$deck" --format png --with-clicks --output "$out" --timeout 60000 > "$out.log" 2>&1
echo "Rendered to $out ($(ls "$out"/*.png | wc -l | tr -d ' ') images, $(grep -c 'Vue warn' "$out.log" || true) Vue warnings)"
echo "Images are numbered by position in this render: NNN-MM.png = slide NNN, click state MM (01 = before any click). Slide NNN is:"; grep -o "$ch/pages/[^ ]*" "$deck" | nl -w3 -nrz -s" = "
