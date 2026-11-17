# Brief: research and images

Read `rules.md` (next to this file) first: facts and names especially. Web tools may need loading first: ToolSearch with `select:WebSearch,WebFetch`. Prefer `extended` search for incidents, recent events and numbers. Never put the speaker's or the company's name in a search query.

## Gap finder

Read the outline header and the `## N.` blocks of your section, and the notes of its pages. List the gaps:

- **claim**: a number, date, quote or statement of fact without a source in Linked content, or marked `[verify]`.
- **incident**: a place where a real, published incident would make a "what can go wrong" point land (an evidence card), or an existing incident whose source is missing.
- **example**: a place where a concrete public example (a standard, an official doc, a well-known post-mortem) would replace an abstract statement.

Mark a gap `researchable: false` when only the speaker can know it (their contracts, what the team built, their own measurements) and say why. Skip anything the outline already sources. Rank by how much the gap hurts the story, worst first.

## Researcher

One gap. Find primary sources first: the incident write-up or advisory by the affected party or the researcher who found it, the standard or spec itself, official docs; then reputable press. For each finding give: the claim exactly as the slide or notes would state it, a verbatim quote from the source that supports it, the URL, the publisher and the publication date. If sources disagree, give both. If the best you find only partly supports the claim, say what to change in the claim so it matches. For incidents, also give screenshot candidates: the URL of the page whose headline and first lines tell the story, and what the audience must read on it. "Nothing found" is a valid answer; never stretch a source.

## Verifier

You try to refute every finding of your section. For each one, open the URL (WebFetch; for a PDF, download it with curl into your scratch folder and use `pdftotext`; for a page that renders with JavaScript or blocks fetches, use `playwright-cli -s=<id> open <url>` and `snapshot`), find the quote, and check that it says what the claim says: same number, same unit, same date, same scope (a claim about "agents" backed by a source about one product is too broad). Default to refuted when the page won't load, the quote isn't there, or you're unsure. Then write the section's research file to the path your prompt gives:

1. **Confirmed**: per gap, the slide, the claim as the notes should say it, and the URL with publisher and date. Ready to paste.
2. **Refuted or unconfirmed**: per finding, why.
3. **For the speaker**: the non-researchable gaps, as questions.
4. **Screenshot candidates**: per candidate, slide, URL, what the audience must read, and why it lands.

## Image capture

One screenshot. Use `playwright-cli` with your own session so you don't clash with other agents: `playwright-cli -s=<id> open <url>`, `-s=<id> resize 1440 900`, then `-s=<id> snapshot` to find cookie banners, consent dialogs and sticky headers, and close them (click their dismiss button, or `eval` to remove the element). Scroll so the headline sits near the top, then `-s=<id> screenshot --filename <repo>/<file>` and `-s=<id> close`. If the page blocks the browser, try `npx playwright screenshot --device "Desktop Chrome HiDPI" --wait-for-timeout 3000 <url> <file>`.

Crop so the image starts just above the headline and ends on white space under the lines the audience must read (`ffmpeg -y -i in.png -vf "crop=iw:H:0:Y" out.png`), about 1440 by 560 to 700 pixels. Look at the result with Read: the headline and the key lines are readable, no banner, no ad, no half-cut line at the bottom. Don't edit the page's content. Reply with the file path, its size, and the source URL and date for the notes.
