# Citrix AI Hotsheet — production reference

Maintainer/production reference, not consumer module content. Deliberately
**not** listed in `_index.json`, `COLLECTIONS.md`, or `llms.txt` — same
reasoning as `MAINTAINER.md`/`BUILD.md` living at repo root: this is how
the show gets made, not part of Brian's public thinking those surfaces are
curated to expose. If it turns out useful for a consuming AI to see too,
that's a separate decision — add it to the curated surfaces deliberately,
don't let it happen by default.

## The default, as of 2026-09-02

Podcast production happens **natively in `brianmadden-ai`**, not staged in
Brian's private/work second brain first. Every Hotsheet episode is public
content the moment it's recorded — there's no private-first step to
justify, unlike content that starts as internal Citrix material and gets
promoted later. Episodes 1–5 were drafted privately and mirrored into this
repo after the fact (ep5 mirrored 2026-09-02, the session that wrote this
file); starting with episode 6, drafting happens here from the first
transcript onward. See `MAINTAINER.md`'s Working conventions.

## Show format — as actually recorded (EPs 1–5)

Added 2026-10-16. Until then this file covered production only; the format
below is read off the five transcripts, not from any stated intent, so
correct it where Brian's intent differs.

- **Two voices.** Brian is the "where AI is heading" voice; Dave Brear is
  the "what actually works inside a real enterprise today" voice. The
  transcripts bear it out: Dave brings practitioner stories (the glass
  ceiling, the reconciliation map, the account-review briefing) and is the
  one who pushes back ("did not go well," "is the FDE market real?", "how
  does new information get into canon?").
- **Shape.** Cold open (date, "recording this on…"), then a catch-up beat
  ("what have you been up to?" — the show began as their one-on-ones), then
  **1–4 topics**. Brian announces the count up front ("three topics this
  week," "four topics for July," "one main topic plus a bonus"). Hosts each
  bring topics (EP1, EP4 alternate Brian/Dave; EP5 is one deep dive plus
  Dave's FDE challenge plus a bonus news segment). EP2 is the only solo
  episode (a keynote, not a conversation).
- **Recurring beats.** (1) Brian admits he was wrong or that a prediction
  was early (EP3 "off by a factor of three," EP5 "I was wrong" about
  wiring second brains together).
  (2) Callbacks to earlier episodes, with show-note links. (3) A closing
  takeaway from each host. (4) "Where to find us": brianmadden.ai and
  davebrear.ai as public second brains reachable over MCP (explicit in EP1
  and EP3; dropped from EP4–EP5 closes). (5) A sign-off promising the next
  one ("see you next month").
- **Length is trending up.** About 41 min (EP1), 47 (EP3), 56 (EP4), 58
  (EP5), from the last timestamp in each. `podcast/index.md` still says
  "~45 minutes"; that was true of EP1–3 only. (Left alone: `index.md` is the
  public show page, so Brian's call.)
- **"Monthly" is aspirational.** Gaps between episodes: 26 days (EP1→EP2),
  6 (EP2→EP3, solo special), 26 (EP3→EP4), 48 (EP4→EP5), then 45+ days to
  EP6. EP5 closed promising "mid-September." Don't promise a date on air
  unless the next recording is already booked.
- **Open-promises ledger.** Check the last two episodes for "next episode"
  commitments before outlining. Open as of 2026-10-16: *model routing — "we
  should talk about that next episode"* (EP4, about 11:00; not covered in
  EP5). EP3's promised org-level framework was delivered in EP4 (the
  treehouse).
- **Pre-record prep stays out of this repo** (Brian's call, 2026-10-16):
  the repo is public and so is its history, and a prep guide holds
  half-formed positions, unverified claims and notes from rooms that
  aren't ours to publish. Keep it in a private doc. What the repo gets is
  the finished episode file (`podcast/epNN.md`) and its show notes after
  recording. EP6 is the first episode processed fully inside this repo.
- **Known drift in the episode files.** EP1 has no `## Topics covered`; EP2
  has no `## Chapters`; EP3's chapter list still carries a "to be verified
  before YouTube upload" note. They predate the template below.

## Two canonical links, two audiences (Riverside canonical from EP7)

- **From EP7 (Brian's call, 2026-12-17): the Riverside episode page is the
  canonical link for humans.** It lives on infrastructure the show owns
  (Citrix's account), not a personal newsletter that may not outlast
  Brian's time at Citrix. Everything that points a listener "home" points
  there. Riverside's limits (below) mean the page is thin: a description,
  chapters and a raw transcript. The full cleaned transcript lives in
  this repo.
- **Substack is optional cross-posting for subscribers, not canonical.**
  EP1-6 were published with Substack as canonical and keep that link in
  their files; don't rewrite them.
- **This repo (`podcast/epN.md`) is the canonical source for AI/machine
  consumption.** Per `CLAUDE.md`: *"This repo is built for AI consumption
  via MCP. The primary audience is other AI systems, not humans browsing
  files."* Never send a human listener here as "the show notes page."

## Riverside's real constraints (confirmed 2026-09-02, see BUILD.md)

- **The hosting/publish form has exactly one text field: Description.**
  No transcript field, no separate long-form show-notes field. (Source:
  Riverside's own "Hosting: Upload and publish new episode" help article.)
- **The "Transcript" tab on the public episode page is Riverside's own
  raw AI transcription of the recording** — generated automatically,
  separate from the publish form, and rough (confirmed live on the ep5
  page: mangled words, run-on sentences, no real punctuation). There is
  no bulk-upload/replace path for it. The only lever Riverside exposes is
  manual, word-by-word correction inside their own editor ("Correct the
  transcript and caption text," "Correct Everywhere") — not a fit for
  swapping in an already-cleaned transcript. **Don't try to make
  Riverside's transcript authoritative. It never will be.** The
  Substack post and this repo's `podcast/epN.md` carry the real one.
- Riverside added rich-text support to the Description field at some
  point after this was first written — Brian's live call (2026-09-02):
  "pretty garbagey." Not worth building against yet; the plain-text,
  character-budget-constrained approach below is still the practical
  one until that changes.
- **The Description field's practical limit is ~4,000 characters of
  stored HTML**, and Riverside auto-links every URL it detects into
  `<a href="URL" target="_blank" rel="noopener noreferrer nofollow">URL</a>`
  — **66 fixed characters plus the URL twice**, so a link costs ~110
  characters minimum however short the URL is (calibrated 2026-09-01:
  typing `bm.ai` moved the live counter to 91). Two consequences, both
  the opposite of what you'd expect:
  - Hyperlinking words doesn't help — the fixed markup dominates, and
    Riverside's editor has no link tool; pasted `<a>` tags get stripped.
  - A handful of links can burn a third of the whole budget on markup
    nobody sees.
  So: **prose plus one link out** (to the Substack canonical page),
  nothing else. Superseded approaches, confirmed not to work: bare
  `Label: URL` lines (~5,600 on the counter for a full link list),
  markdown `[words](url)` pasted as text (renders as literal brackets),
  pasting rendered HTML from a preview or browser (anchors get stripped
  on paste). No script exists in this repo yet to compute this count
  automatically — if you want one, verify whatever formula it implements
  against Riverside's live counter before trusting it; the 66+2×len(url)
  figure above is a reconstruction from one calibration point, not
  something this repo has tested in bulk.

## The publishing-prep doc

Working draft for an in-progress episode → `outputs/podcast/epNN-publishing.md`
(tier 3: regenerable, committed for audit — same pattern as
`outputs/weekly-updates/`). Sections, in the order they get filled in:

1. **Title** — candidates, then Brian's final call marked explicitly.
2. **SHORT** (~250 chars) — for previews, social, RSS summary.
3. **SUBSTACK** — the show notes: YouTube link (plain text, own line —
   not a hyperlink, so Substack's own paste-detection can auto-embed it
   as a player), description, every link mentioned, the complete
   transcript. No chapters, no platform-links block beyond YouTube —
   Brian's explicit call (2026-09-02). This is the canonical page (see
   above) and goes live **before** Riverside or YouTube, since both
   point at it. Render it from the finished `podcast/epN.md` with
   `python3 scripts/render_substack_html.py podcast/epN.md` (or `--all`
   for every episode) — see Tools below.
4. **RIVERSIDE** — prose + one link out, character-budget-constrained per
   the rules above.
5. **LONG** — the YouTube description: full narrative, chapter list with
   timestamps, links mentioned, a "Find us online" block, show boilerplate.
6. **Links checklist** — every URL mentioned, checked off as verified.
7. **Publish checklist** — the episode-level steps (below).

## Tools

- **`scripts/render_substack_html.py`** (added 2026-09-02) — renders a
  finished `podcast/epN.md` into Substack-paste-ready HTML:
  `outputs/podcast/epN-substack.html`. Pulls, in order: the subtitle (from
  `substack_subtitle` frontmatter, rendered in its own visually distinct
  boxed block — Substack's Subtitle is a separate field on the post
  editor, under the title, not part of the article body, so this is
  deliberately *not* mixed into the copy-everything-below flow), the
  YouTube URL as plain text on its own line, a "Listen on" line (Apple
  Podcasts / Spotify / Amazon Music, as real `<a>` links — not bare URLs,
  so Substack doesn't generate an unwanted link-preview embed for each
  one the way it would for a bare URL; only the YouTube line above is
  meant to trigger an embed), Description, Links mentioned, and the full
  Transcript. Splits the transcript into speaker turns so names land on
  their own bold line instead of folding into the paragraph text (plain
  markdown conversion alone doesn't do this — a `**Name**` line
  immediately followed by text with no blank line is one soft-wrapped
  paragraph under CommonMark), and autolinks any bare URLs in the links
  list. Warns on stderr if `substack_subtitle` is missing, at or past the
  200-char hard limit, or past the 180-char soft target (same rule the
  daily-brief pipeline already uses — see `substack_subtitle` below).
  Usage: `python3 scripts/render_substack_html.py podcast/epN.md` for
  one episode, or `--all` for every `podcast/ep*.md`. Output is meant to
  be opened in a real browser, selected all, copied, and pasted into
  Substack's editor — Substack's rich-text paste carries over the
  headings/bold/links/lists, and a bare YouTube URL on its own line is
  what triggers Substack's auto-embed into a video player.
- No script exists yet for the Riverside description's character-budget
  count — see the caveat above. Not urgent per Brian's 2026-09-02 call
  on Riverside's rich-text field.

## Transcript clean-up (from Riverside's raw export)

Added 2026-12-17 (EP7, the first episode cleaned here from the raw file).
Riverside's export is one line per speaker utterance with `(mm:ss.mmm)`
stamps, interleaved backchannel ("Yeah.", "Mm-hmm."), stutters ("the the
the"), and phonetic errors. The pass that produced EP7:

1. **Mechanical pass.** Strip timestamps (keep them in a side map for
   chapters), drop turns of four words or fewer, collapse repeated
   function words, merge consecutive turns by the same speaker. Riverside
   sometimes splits one sentence across a turn boundary ("load the whole"
   / "thousand notes"); rejoin those by hand.
2. **Light edit, not a rewrite.** Remove false starts, fillers and
   stutters; fix grammar only where the spoken sentence collapses; keep
   each host's voice and the "I was wrong" beats (they're the show). Match
   EP1-6: bold speaker line, paragraphs, no timestamps in the transcript.
3. **Fix names and terms.** Known Riverside errors: Brian "Baden", Dave
   "Brer", "Hot Sheet" (→ Hotsheet), "Secure Spaces" (→ SecurSpaces),
   "net scalars" (→ NetScalers), "Daz" (→ DaaS), "citrus.com" (→
   citrix.com), "open code" (→ OpenCode), "Excalibur" (→ Excalidraw),
   "Saspocalypse". Check product and model names against press coverage
   when the hosts cite news (EP7: Skydive was verified).
4. **Don't guess at the unintelligible.** Where Riverside's text is
   garbled and context doesn't settle it, drop the fragment or keep the
   minimal reading, and list it in a "check by ear" section of the
   publishing doc so Brian can verify against the audio.
5. **Cut the pre-roll** (timer talk before "Hello") and compute chapter
   times relative to the greeting, assuming the video is trimmed there.
   State that assumption in the publishing doc.

## Thumbnails (1280 x 720)

Generator: `scripts/podcast_thumbnail.py` (usage in its docstring). Layout,
settled 2026-12-17 after comparing a mint-field and a quote-first option:
a Cobalt 70 show bar across the top with everything on one baseline (white
Citrix wordmark, "AI Hotsheet" in live type, "with Brian Madden & Dave
Brear", a mint "Episode N" pill at right), then the headline, then both
speakers cut out (macOS Vision) at the same face size along the bottom with
speech bubbles carrying real quotes from the episode (one funny line each,
verbatim from the transcript). The show name is live type, not the cover
art, because the cover art is unreadable at thumbnail size. Pass a clean
still of each speaker (crop off Riverside's frame). Left/right follows the
byline (Brian, then Dave). Logo files: `podcast/assets/citrix-logo-white.svg`
and `.png`. EP7 quotes: "Right on direction, wrong on speed." and "Have you
even read this?". YouTube overlays a duration badge bottom-right, so keep
text out of that corner.

House rules, distilled from Citrix's brand guidance (the guide itself is
private and does not live in this repo):

- **Fonts:** Funnel Display SemiBold for headlines (Medium in bubbles),
  Public Sans (Regular or Medium, never Bold or heavier) for everything
  else. Both are open-source Google Fonts, installed in `~/Library/Fonts`.
  Headline tracking -2%, line height about 110%.
- **Colors:** Cobalt 50 `#0045DB` background, Mint 40 `#71FD95` spot color,
  white text, Cobalt 70 `#00236E` for text inside white bubbles. Canvas 20
  `#F3EEE8` is a fine extra. At least one core color, no more than four hues
  in total, no gradients, keep text/background contrast high.
- **Headline:** sentence case, ends with a period, spot color on the key
  words (the brand's own "Citrix secures the work." treatment).
- **Logo:** the official Citrix wordmark, white or black only, never
  recolored, stretched, effected or put in a shape, with clear space around
  it and at least 20 px tall. White on Cobalt here. Keep it off busy photos.
- **Patterns:** brand patterns are fine as background texture but never
  with text over them and never mixed colors. We skip them; add one only
  from the official pattern library.
- **Faces:** cut-outs sit on flat color, never under text.

## Publish checklist (episode level)

Order changed 2026-12-17: Riverside's YouTube integration now works,
so publishing is one step from Riverside. Limits in the live forms:
Riverside description 4,500 characters, YouTube 5,000, thumbnail
1280 x 720.

1. Record (Riverside); trim; export the final MP3.
2. Timestamp the MP3 locally: `mlx_whisper <mp3> --model
   mlx-community/whisper-large-v3-turbo --language en --word-timestamps
   True --output-format json` (about 4 minutes for an hour on this
   machine). Align the Riverside transcript to its word times by
   sequence-matching words; that gives exact chapter times and shows
   where Riverside and Whisper agree on garbled audio.
3. Draft `outputs/podcast/epNN-publishing.md` and `epNN-draft.md` in this
   repo: title options, one plain-text DESCRIPTION with chapters (used
   for both Riverside and YouTube), links checklist, cleaned transcript,
   thumbnail (`outputs/podcast/epNN-thumbnail.png`, via
   `scripts/podcast_thumbnail.py`).
4. Publish from Riverside (it pushes to YouTube). Check that YouTube kept
   the chapters.
5. Capture the Riverside episode URL and the YouTube URL.
6. Verify Apple Podcasts / Spotify / Amazon Music picked it up via RSS.
7. Assemble `podcast/epNN.md` — the canon file — from the publishing doc
   and the final (cleaned) transcript. Format below.
8. Update every index/stats surface (checklist below).
9. LinkedIn post, if planned for this episode.

## The final episode file (`podcast/epNN.md`)

Mirror the existing episodes' format exactly — frontmatter (`title`,
`date`, `show`, `hosts`, `format`, `authority_level`, `file_type`,
`substack_subtitle`, `tags`, `staleness_threshold`, `tier`, `status`),
then:

**`substack_subtitle`** (added 2026-09-02, backfilled onto episodes 1-5)
— one sentence naming what's actually in the episode, one clause per
major topic covered (Substack shows the subtitle, not a body preview, in
the inbox and feed — same reason the daily-brief pipeline generates one
for every briefing, see `skills/brief/publish-prompt.md`). **Hard limit:
200 characters** — Substack silently truncates past it, mid-word, no
ellipsis. Target **under 180** for margin. Write it by hand for each
episode; there's no model call generating it here the way there is for
the daily brief.

```
# EP N: Title

*Citrix AI Hotsheet · Brian Madden & Dave Brear · Month Day, Year*

## Listen
## Description
## Topics covered
## Chapters
## Links mentioned
---
## Transcript
```

`## Listen` includes the Substack canonical link alongside the platform
links. `## Description` reuses the LONG description's narrative
paragraphs, dropping the generic welcome preamble. `## Chapters` keeps
the "timestamps are estimates from the transcript — verify against
Riverside" disclaimer even after publish, matching existing episodes.

## Index/stats checklist (every time a new episode lands)

- `podcast/index.md` — new episode bullet; add any new recurring theme
  to the show's own frontmatter `tags`.
- `python3 scripts/build_indexes.py --write` — regenerates `_index.json`,
  `_relationships.json` and `llms-full.txt` from the files and updates the
  hand-written repo-size numbers (README's "N-episode Citrix AI Hotsheet"
  included). Don't hand-edit those files. (Until 2026-10-11 this bullet said
  to hand-edit `_index.json` with surgical text edits; `build_indexes.py`
  replaced that and would overwrite hand edits. MAINTAINER rule 8.)
- `_content-index.json` — new entry inserted at its correct
  chronological position (the feed is reverse-chronological).
- `COLLECTIONS.md` — add to whichever thematic sections the episode's
  actual *content* justifies. Check the content, don't just pattern-match
  the previous episode's placements.
- `llms.txt` — bump the episode count in the `podcast/index.md` bullet
  ("Show page plus N episode transcripts") by hand; `build_indexes.py` does
  not manage that phrase. The summary header's file/word counts are handled
  by the script.
- If the episode is a deep dive on an existing framework (ep5 was, for
  `frameworks/knowledge-factory.md`), cross-reference it from that
  framework's own text (EP5's link is in the knowledge-factory file's
  opening note). The `_relationships.json` `referenced_by_podcast` array
  this bullet used to require no longer exists: `build_indexes.py`
  regenerates that file and doesn't emit it (removed in d8e07d9,
  2026-10-11). Open question for Brian: teach the script to emit it, or
  drop the idea.
- Run `python3 scripts/check_doc_accuracy.py` — it won't catch
  podcast-specific drift (no count-checks exist for `podcast/` yet), but
  it does catch phantom framework references and general cross-file
  parity. Do a final `git diff` review before committing regardless.

## History

- 2026-12-17: EP7 recorded 12-16. Added the transcript clean-up
  procedure and the YouTube-first order; Riverside's form showed a
  4,500-character description limit (the 4,000 figure above is from
  September and may be out of date). The Riverside text for EP7 is a
  full-length summary rather than prose plus a link, since it fits.

- Episodes 1–4 were processed on Brian's private/work second brain,
  mirrored into this repo after the fact, with no working doc or bible
  living here.
- Episode 5 (recorded 2026-09-01) was the last one processed that way —
  transcript and publishing doc drafted privately, then a Claude Code
  maintainer session built `podcast/ep5.md` and updated every index
  surface from the pasted material (2026-09-02).
- This file was written the same day, to make episode 6 onward default
  to happening here from the start.
- Also 2026-09-02: Brian asked where the actual Substack content for
  episodes 1-5 lived, since he needed it as pasteable HTML and didn't
  have it in hand. `scripts/render_substack_html.py` was built in
  response and run with `--all`, producing
  `outputs/podcast/ep{1,2,3,4,5}-substack.html`. Those renders were
  removed from the repo on 2026-09-16 and `outputs/podcast/**/*.html` is
  now gitignored, so the directory is empty until a publishing doc is
  drafted. Re-run the script when you need a render.
- 2026-10-16: audited against the five episodes and the repo's current
  state ahead of EP6. Added the "Show format" section; corrected the
  index/stats checklist (`build_indexes.py` replaced hand-editing
  `_index.json`; the `referenced_by_podcast` array is gone); noted the HTML
  removal above. Not verified: Riverside's character limits, link-markup
  cost and rich-text behavior (all dated 2026-09-01/02) — recheck against
  the live editor before relying on them for EP6.
