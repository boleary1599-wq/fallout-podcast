# F.A.L.L.O.U.T. — MASTER EPISODE SPECIFICATION
Version: 2.0 — 22 November 2026
Repository: boleary1599-wq/fallout-podcast
Published site: https://boleary1599-wq.github.io/fallout-podcast/

## Purpose
This is the authoritative handover for future ChatGPT conversations working on F.A.L.L.O.U.T. episode pages. Read this file FIRST, then inspect the actual GitHub files and current HTML/CSS before editing. Do not rely on recollection or assume a previously described fix is present.

## Reference files
- Visual benchmark: episodes/podbean-fa2d58cfa40cb1.html (Episode 6; visually approved reference, NOT a clean CSS implementation).
- Current episode under repair: episodes/podbean-5dd5c9c1ef02fc.html (Episode 30).
- Shared styles: styles.css and episode-layout.css.
- Episode 30 original machine transcript: transcripts/ep030.txt.
- Episode navigation script: episode-navigation.js.
- Patreon: https://www.patreon.com/c/FALLOUTPODCAST238
- Episode 30 audio URL and Podbean link are already in its page; preserve them.

## Canonical page order (NON-NEGOTIABLE)
1. Site header, logo, top-right Patreon link.
2. Four-head original cartoon banner.
3. Episode number and title (title white/yellow split; readable, bold).
4. Audio player and original Podbean link.
5. Episode-specific original artwork / thumbnail, full column width.
6. Three navigation links: Read the essay | Results | Read the transcript. THESE GO BELOW THE ARTWORK, ABOVE THE ESSAY.
7. Complete critical essay.
8. Complete readable transcript.
9. Results section showing all four matchups, with BOTH winners and losers.
10. Back-to-top control and footer.
The navigation links may jump to sections lower on the page; the Results section itself goes AFTER the transcript.

## Geometry and design
- One centered content column, MAXIMUM 850px wide. Header/hero title, player, artwork, essay, transcript, results all align to that column.
- Cream paper background (#f2efe4), dark navy text for essay and transcript cards. Dark navy page background (#080d21), white/ivory and bright yellow (#ffe000) accents.
- Episode title bold condensed display type, split white/yellow (no all-yellow or tiny title). Compare with Episode 6 visually.
- The original cover artwork is displayed at natural aspect ratio, full column width, no forced fixed height, no crop or excessive whitespace. Small controlled gap (~12–20px) to navigation links and essay.
- No overflow or horizontal scrolling; responsive on mobile. Comfortable text sizes (essay roughly 17–18px; transcript roughly 17–19px) and clear headings.
- Results use aligned matchup rows with the winner highlighted and the loser explicitly visible.
- Keep the original four-head banner, early/late episode-specific artwork distinctions and original episode media links.
- Do not make the artwork, title, player, or essay different widths.

## CSS engineering rules
- Prefer ONE canonical shared stylesheet / one reusable episode structure. Fix root cause, not symptoms.
- DO NOT append successive page-specific <style> overrides to override previous overrides.
- Episode 6 has many accumulated CSS blocks: treat it as a VISUAL reference, not code to copy blindly.
- Episode 30 currently also has multiple patch blocks; clean/consolidate them as part of the next refactor, after reviewing specificity and all dependent styles.
- Inspect styles.css, episode-layout.css, episode-navigation.js, and the target HTML before changing structure. Watch for selectors using !important, CSS grid/flex, .wrap, .page-body, .episode-original-art, .jump, .paper, .episode-transcript, .episode-results-bottom.
- Avoid global changes that break other episodes. Prefer tested reusable class rules; verify effects before rolling out.
- Preserve all content while refactoring; avoid deleting the essay, transcript, original audio, links or results.

## Original audio acquisition and Whisper transcription — LOW-INTERVENTION WORKFLOW
**Goal:** For each new episode, the assistant handles finding the original audio, acquiring a temporary working copy, transcription, cleanup, GitHub upload and disposal of the temporary MP3. The user should normally do nothing except provide the episode number and, if genuinely necessary, paste a short Terminal command supplied by the assistant. Do not make the user manually hunt for files, install software, upload MP3s, split recordings or copy transcripts if a connected tool can do it.

1. **Check for an existing transcript FIRST.** Use GitHub to look for `transcripts/epNNN.txt` (and any original transcript/source transcript already in the repository). If a complete, usable transcript exists, reuse it: do not download or transcribe the audio again merely for convenience.
2. **Find the authentic episode source.** Inspect the target episode page's existing Podbean/audio link, and if needed locate the corresponding official F.A.L.L.O.U.T. Podbean episode. Verify episode number/title before fetching. Prefer the direct original audio file URL from the episode's player/feed rather than third-party reuploads. Preserve the published audio URL and player; never remove or replace them while cleaning up temporary files.
3. **Acquire a temporary MP3 only when necessary.** Download the original recording to a clearly identified temporary working path in an accessible assistant workspace. If a connected tool or environment cannot access the audio, explain the actual limitation and choose the simplest supported alternative. Do not claim to have downloaded audio without verifying the file.
4. **Use OpenAI Whisper for transcription, preferably the `small` model** (the requested balance of quality, speed and resource use), with English language specified. Where locally available, use a compatible Whisper installation and ffmpeg; prefer a transcript with segment timestamps. The exact command depends on the user's machine and installation. Example ONLY for a working local Whisper CLI: `whisper episode.mp3 --model small --language English --task transcribe --output_format json --output_dir ./transcript-output`. Do not assume the assistant has a Whisper executable or the user's local filesystem; check first.
5. **Minimise user work.** The assistant should carry out tool-supported operations directly, including fetching, processing, verifying and uploading. If local execution is essential because the assistant cannot run Whisper or access the audio, give the user one concise, copy-and-paste Terminal command or small script with paths adjusted to their setup. Explain what it does and what output is expected; do not imply that pasting code grants the assistant control of the user's Mac. Avoid repeated multi-step instructions or asking the user to manually move files.
6. **Inspect transcript quality.** Check beginning, middle, ending and approximate coverage against the recording. Restore proper Fall song titles and obvious recognition errors without inventing dialogue. Maintain timestamps and preserve the complete source text. Whisper `small` does **not** inherently identify speakers: diarization/attribution requires separate audio/context verification, and unverified labels must not be passed off as fact.
7. **Save the durable output to GitHub.** Upload the complete timestamped transcript under `transcripts/epNNN.txt` (or the repository's established canonical transcript convention) and ensure the episode page links to it. Confirm a successful GitHub commit and verify that the transcript is accessible **before deleting any temporary audio**.
8. **Delete the temporary downloaded MP3 after success.** Once the full transcript is securely committed and checked, remove ONLY the specifically identified temporary MP3 in the assistant's workspace (or a temporary local file created expressly for this workflow, with a safe, explicit cleanup command if the user must execute it). Never delete the original recording from Podbean, any existing user-owned MP3, the site's player URL, or unrelated audio. Do not run a broad deletion or destructive wildcard. If transcription or upload fails, retain the temporary file until recovery is possible, and explain what remains.
9. **Report succinctly.** Confirm the episode source, model actually used, transcript path, commit status, whether temporary MP3 cleanup was actually performed, and any attribution/quality limitations. Never claim Whisper was run or an MP3 was deleted without tool confirmation.

**Operational preference:** This should feel like an assistant-managed pipeline, not a user-managed technical project. One short Terminal paste is an exception, not the default. If a required capability is unavailable, ask for the smallest possible user action rather than pretending it worked.

## NON-NEGOTIABLE IMAGE / NAVIGATION / ESSAY TYPOGRAPHY CHECKS (EP31 regression, 22 Nov 2026)
- **No large empty gap before or after the original episode artwork.** Inspect the space between audio/player, artwork and the three navigation boxes. The artwork must render at its natural image ratio, with `height:auto`, no fixed height, `min-height:0`, no artificial aspect ratio or oversized figure margin. Check inherited global `.page-body` padding and browser default `figure` margins. Keep only a modest intentional vertical gap (roughly 12–20px).
- **The three navigation boxes MUST align precisely with the artwork's left and right edges.** The artwork, navigation and essay use the same 850px centred column. Navigation grid must be `width:100%`, `grid-template-columns:repeat(3,minmax(0,1fr))`; each button fills its grid cell with `width:100%;box-sizing:border-box`. Do not let shared global `.jump a` rules revert them to inline-block or add unaccounted widths.
- **Essay HTML semantics are critical.** The essay title is ONE standalone `<h2>` (or appropriately nested heading), followed by a separate smaller italic deck `<p>`, then a separate compact byline `<p>`. Each thematic section heading is a standalone `<h3>`, and the following prose is in normal `<p>` elements. NEVER embed the deck, byline or opening paragraph inside a heading. Do not render raw Markdown underscores in HTML headings.
- **Type hierarchy:** Main essay heading bold condensed ~30–43px; deck italic ~17–20px; byline ~13px; thematic section headings ~22–29px; body Georgia ~16–18px with generous leading. Headings must never consume full paragraphs in huge type. Match Episode 6's editorial rhythm.
- **Check generated markup, not just word count.** Programmatically assert each heading closes before prose starts; verify all section headings and deck/byline are separate nodes. Inspect source around the start of the essay. Do not claim visual QA unless a browser screenshot/render has actually been inspected.
- **Fix root causes in the existing CSS block.** Do not append yet another stylesheet or override layer. Where a global selector interferes, use targeted selectors within the episode's existing style block or refactor the original rules.
- **Prepublish checklist:** zero oversized gaps, artwork and all three boxes exactly edge-aligned, equal box heights and type sizes, essay title/deck/byline/section headings/body in distinct properly sized elements, and desktop/mobile no horizontal overflow.

## EP31 VERIFIED ROOT CAUSE AND CONSISTENT EDITORIAL PANELS (22 Nov 2026)
- **Critical global CSS trap:** `styles.css` contains a legacy **MASTER 56** rule applying `::after` to `.page-body .jump`, inserting a `height:clamp(190px,30vw,330px)` pseudo-element with an extra cover image. When the page already includes a real artwork figure BEFORE navigation, this pseudo-element becomes an invisible/duplicate 190–330px grid row and creates a massive gap before the essay. On pages using the real artwork element, explicitly disable the pseudo-element in the EXISTING episode stylesheet: `.page-body.wrap .jump::after{content:none!important;display:none!important;height:0!important;margin:0!important}`. Better long-term: remove/refactor the legacy global pseudo-element only after auditing affected earlier episodes.
- **Essay and transcript must share the SAME visual treatment:** matching 850px outer width, cream `#f2efe4` panel background, navy `#18243c` text, identical panel padding, matching heading family and hierarchy, matching Georgia body text ~16–18px/1.8. The transcript must NOT suddenly switch to a dark navy container with separate white rounded cards for each passage. Use continuous cream paper with discreet dividers between turns. The results may remain navy/yellow.
- Inspect both the page's actual HTML and global CSS for generated content/pseudo-elements and inherited spacing, especially if a large gap persists after fixing normal margins. Screenshots take priority over assumptions.
- Keep original episode artwork above navigation, navigation immediately above essay with 12–24px spacing, and a modest 20–30px gap between essay and transcript.

## EP31 follow-up: transcript width and clean named speaker labels
- Transcript and essay must have **exactly the same outside left/right edges**: both are direct children of the same 850px `.page-body.wrap` container, both use `width:100%;max-width:100%;box-sizing:border-box`. Beware global `.episode-transcript` rules that give it a narrower percentage or max width; inspect computed widths and screenshot.
- Every transcript passage should have an **explicit speaker label**. Where the recording or transcript does not support confident identity, the user prefers a **best-effort named guess** rather than a blank/anonymous passage, but show **only the speaker name** (and timestamp) on each transcript passage. **Never append 'estimated attribution', 'provisional' or other repeated qualification to speaker labels.** Put a single concise disclosure near the transcript introduction if audio verification has not been performed; do not imply that unverified assignments are verified. Do not automatically alternate or cycle names to fill gaps: use actual audio and conversation cues wherever possible, and preserve the original unmodified transcript for comparison. Treat automated guessing as an interim draft requiring an audio attribution pass.
- Avoid arbitrary fixed-size timestamp batches masquerading as speaker turns. Group by conversational flow, keep original timestamped source available, and make clear if diarization has not been independently checked.

## Essay standards — MANDATORY FOR EVERY NEW EPISODE
- **Length: 1,500–2,000 words** of actual essay prose, excluding transcript, results and navigation. Count words before publishing. Do not silently deliver 150–200 words.
- **The Quietus-level criticism**: original, ambitious, specific, funny, intellectually engaged and rooted in the music, not generic AI review language.
- Read the **complete original episode transcript** first. Extract concrete musical observations, disputed readings, jokes, production details, comparisons and unexpected high/low cultural references from it. Use additional outside references and verified Fall knowledge where they genuinely deepen the argument; distinguish documented facts from interpretation.
- Build a **single coherent critical argument** as a sustained narrative. Prefer no conventional section headings or just 2–3 unobtrusive breaks where the narrative genuinely needs them; do not mechanically split an essay into 4–8 mini-articles. Mix, cross-reference, contrast and return to the songs throughout. **NEVER make one section per song**, nor disguise eight track-by-track mini-reviews as themes.
- **Do not mention the podcast hosts, guests, panel, episode discussion, transcript or voting inside the essay.** The result must read as independent music criticism, not a podcast recap.
- Balance highbrow references (literature, philosophy, art, theory) with lowbrow references (regional British culture, television, comics, sport, pubs, pop, absurdity). References must be pertinent and illuminating, not a random name-dropping list.
- Ground claims in audible details: guitar, drums, voice, groove, structure, production, period, performance, lyrics where verified. Include genuine Fall expertise.
- Voice: literate, darkly comic, unpredictable, occasionally surreal, and economical. No generic concluding platitudes. Give the piece a compelling title and an actual argument.
- Do not invent lyrics, events, quotes, recordings, biographical facts or transcript evidence. Verify external facts where necessary.
- Anti-Bollocks scorecard: Musical specificity /25; Fall expertise /20; transcript fidelity /20; original criticism /15; voice/humour /10; economy /10. Target at least 85/100.
- If user wants to approve the essay, present it in chat first and publish only after approval. Preserve the **full approved text** when inserting it into HTML; don't substitute a shorter version.

## Editorial benchmark: Nige Tassell in The Quietus (approved 22 Nov 2026)
- **Reference:** Nige Tassell, “From Langley Park to Mendips: Driving Through the Prefab Sprout Back Catalogue”, *The Quietus*, 7 November 2026. This is an APPROVED model for editorial rhythm, natural humour, narrative continuity and paragraph development; do not imitate or reproduce its wording or invent a comparable first-person journey.
- **Narrative first:** Establish one compelling, transcript-grounded story or critical question, and let the musical evidence unfold within it. Albums and songs are evidence within the argument, not obligatory separate chapters or a release-by-release checklist.
- **Continuous prose:** Prefer an uninterrupted essay with perhaps two simple section breaks; conventional subheadings are optional, not the default. Never use eight headings merely to simulate structure.
- **Developed paragraphs:** Usually roughly 70–150 words, with natural variation. Avoid repeated one-sentence paragraphs, artificial dramatic line breaks and punchline-per-paragraph cadence. A short paragraph must earn its emphasis.
- **Restraint and specificity:** Humour should arise from observed detail, real musical contrasts, place and cultural context. Do not fill the essay with clever-sounding metaphors, generic grand pronouncements, or gratuitous references to Kafka, Ballard, etc. High/low references should do analytical work.
- **Human editorial voice:** Trust the reader, allow ambiguity and competing interpretations, and follow an idea across several connected paragraphs rather than presenting a string of isolated aphorisms. The ending should grow out of the opening and evidence, not announce a sweeping moral.
- **Source backbone:** Read the entire episode transcript and extract its specific observations, contradictions, musical details, comparisons and tangents. Transform them into independent criticism without referring to the hosts or pretending to have witnessed unverified events.
- **Example, Episode 37:** The story is the changing personnel, Marcia Schofield's keyboard contribution, Dave Bush's arrival, the guitar/drums/programming tension, studio-versus-Peel differences, and the contradictory success of “Free Range”. Do not merely write four sequential album reviews. The earlier Episode 37 essay was rejected for exactly this failure; do not treat its publication as editorial approval.
- **Approval remains mandatory:** Show the full revised essay, verified 1,500–2,000-word count and Anti-Bollocks assessment, and wait for explicit approval before publishing.

## Transcript standards — MANDATORY FOR EVERY NEW EPISODE
- **COMPLETE TRANSCRIPT, no omissions.** Read the exact original source file, preserve every available spoken passage in order, including intro, all song discussions, voting, tangents and closing. Do not paraphrase the dialogue or invent missing material.
- **Attribute EVERY speaker turn**, not only some turns. Identify and separate speaker changes as accurately as the available audio, transcript and contextual evidence permit. Regular voices: Phil, Ezra, Al and Brendan; include actual guest names when supported. Never default all turns to Brendan, rotate names by time, or assign names by arbitrary text heuristics.
- **ALWAYS use a best-effort named speaker attribution for every displayed turn. NEVER print "Speaker unverified", "Unknown speaker", "Speaker A/B", or repetitive uncertainty labels in the published transcript.** First investigate the audio, context, introductions, direct addresses, voice continuity and conversational turn-taking. Regular speakers are Brendan, Al, Ezra and Phil, with guests named where supported. Make the strongest contextual judgement for each turn; do not assign names through arbitrary rotation, time gaps alone, or blanket defaults. Do not describe these best guesses as audio-verified facts.
- **CHUNK TRANSCRIPTS INTO READABLE CONVERSATIONAL TURNS, NOT ONE CARD PER MACHINE TIMESTAMP.** Merge adjacent source segments attributed to the same speaker into substantial, natural paragraphs wherever possible, retaining a timestamp at the beginning of each turn. Split at genuine speaker changes, topic transitions or reasonable paragraph boundaries; avoid giant walls of text. Preserve every available spoken passage in original order, including short interjections, without silently dropping dialogue. Machine timestamps are NOT automatically speaker boundaries.
- **ONE disclosure only, at the top of the transcript:** when names are inferred rather than verified by listening, say once that speaker assignments are best-effort contextual attributions and may contain errors. Do not repeat "estimated", "provisional" or "unverified" beside individual turns. Keep the original raw transcript linked for auditability.
- Correct obvious speech-to-text spelling and punctuation errors where confidently supported, especially Fall song titles and known names, without rewriting speech or silently inventing words. Flag unresolved ambiguous phrases.
- Use readable cream transcript cards, dark text, consistent speaker/time labels and comfortable type. No giant walls of text or tiny print.
- **No artificial song-pair section headings or enormous blank gaps within the transcript.** It must read as a continuous conversation; only the main 'Full transcript' heading is necessary.
- Provide access to the unedited source transcript. Describe machine transcription or uncertain speaker attribution accurately; never claim full verification or proofread status without actually doing it.
- Audit transcript completeness against the original source: compare the beginning, middle, ending, and source coverage/length before publishing.

## Results standards
- Read the actual transcript vote/conclusion and cross-check matchups before publishing.
- Explicitly show winner AND loser for all four contests.
- Episode 30 verified outcomes:
  - Pay Your Rates defeated Mother-Sister!
  - Entitled defeated The Legend of Xanadu
  - One Day defeated On My Own
  - Theme from Sparta F.C. defeated Slippy Floor
- The results SECTION belongs AFTER the full transcript.

## Release checklist
[ ] Fetch the latest actual target file from GitHub, and inspect shared CSS/JS.
[ ] Confirm exact title, date, original Podbean/audio source URL and artwork; reuse existing transcript or obtain audio with minimal user involvement.
[ ] Confirm order: banner → title → player → ARTWORK → NAV LINKS → ESSAY → TRANSCRIPT → RESULTS.
[ ] Confirm every major element aligns to one 850px centered column.
[ ] Confirm no giant gap below image, no crop, no overlapping title, no overflow.
[ ] Count essay words: 1,500–2,000, thematic rather than song-by-song, no host mentions, strong music-specific and high/low references.
[ ] Confirm Whisper small (if transcription needed) actually ran, transcript complete and continuous, readable, timestamped; speaker identities evidence-based, no artificial section headings.\n[ ] Confirm transcript committed to GitHub, then delete only verified temporary downloaded MP3 and report cleanup status.
[ ] Confirm all four results with winners AND losers.
[ ] Check desktop and mobile rendering if a browser/screenshot facility is available; if not, say visual verification was not possible.
[ ] Commit once with a clear message; verify successful commit and ideally refetch file.
[ ] Report actual changes and any outstanding limitations honestly.

## ABSOLUTE BAN: generic transcript speaker placeholders
- **NEVER publish a transcript turn with the speaker label "Conversation".** This is specifically prohibited, alongside "Unknown", "Speaker A/B", "Speaker unverified", "Unattributed", "Narrator", "Voice", "Participant", or similar generic stand-ins.
- **Every transcript turn must have a PERSON'S NAME, even when attribution is uncertain.** The user explicitly prefers a best-effort named guess to any placeholder. In episodes with guests, consider the guests as well as Brendan, Phil, Ezra and Al.
- Determine names from introductions, who is being addressed, question-and-answer continuity, characteristic opinions, and nearby dialogue; audio-verify where possible. Never simply rotate names, use fixed-length time windows as speakers, or label everybody Brendan.
- It is acceptable to be wrong; it is not acceptable to hide missing attribution behind "Conversation". Give one honest disclosure near the transcript introduction that names are best-effort and not audio-verified, plus a link to the raw source.
- **Pre-publication gate:** Search the rendered HTML for forbidden generic labels (especially `class="speaker-tag">Conversation`) and refuse to declare completion until all transcript turns carry actual personal names.

## Rotating fictional Fall-related essay authors — PERMANENT RULE
- **Every new episode essay MUST have a different fictional author byline inspired by The Fall.** No permanent house critic, no repetitive reuse of Dr. M. Hexen, Professor D. Temperance or any other recent byline. Choose a fresh invented name for EACH episode, referencing a Fall song, lyric, album, character, personnel or recurring mythology.
- Names should be witty, varied, plausible as eccentric critics and recognisably Fall-connected. Vary titles and roles (e.g. Dr., Reverend, Inspector, Sister, Esq., ordinary names); do not just swap one academic title for another.
- Examples for inspiration ONLY, not a fixed rotation: J. Hanley, Esq.; Sister Fiery Jack; Neville Pseud; Inspector Kicker; R. D. Container; Reverend B. B. Slates; Dr. C. B. Melling. Invent further names rather than cycling endlessly through these examples.
- The byline is a **fictional editorial persona**, not a real critic or a claim that a real person wrote the essay. Where helpful, identify it as a fictional byline.
- Pick a name that suits the episode's musical/literary themes, and keep it consistent between the approved essay and the published HTML. Do not change previously approved bylines unless asked.
- **Established examples:** Episode 34 — Dr. M. Hexen; Episode 35 — Professor D. Temperance. Episode 36 must use a different, newly invented Fall-related name.

## Approved current reference and Episode 34 handover — 22 November 2026
- **Episode 31 remains the approved layout/code reference:** `episodes/podbean-72be194d2fc8c8.html`. Episode 6 is the older visual benchmark. Do not default to Episode 30 or copy Episode 34 blindly; inspect 31 and the current target.
- **Episode 34 is available as a recent worked example:** `episodes/podbean-c72dc730fd0dbb.html`; original transcript `transcripts/ep034.txt`. Title: *Mr Gates Is Aghast!*; 20 February 2022; guest Chris Barrow. Original Podbean audio/player and early-era artwork are already in the HTML. Its essay *The Art of Getting It Wrong* has seven sections and approximately 1,759 words in the currently fetched page. The page has 142 grouped transcript turns and four winner/loser matchup rows.
- **Episode 34 results, checked against its page and closing transcript:** New Face in Hell > Rollin' Dany; I'm Frank > Just Waiting; The Early Life of Crying Marshal > Pearl City; Remainderer > Pre-MDMA Years.
- **Approval gate:** The user wants to read and approve the ESSAY before a new page is published. First produce the full 1,500–2,000-word essay with an actual count, invite approval, and only then commit the episode page. Do not treat praise for an earlier episode as approval for a new essay.
- **Essay source discipline:** Read the complete existing transcript first, build an original argument around the recording's distinctive observations, and research/verify uncertain historical or discographical claims. Avoid invented facts and song-by-song section structure. Preserve the user's approved wording when building the page.
- **Attribution honesty:** Do not cycle speaker names mechanically or infer identity from timestamp gaps alone. Use direct address, question-answer continuity and voice/audio evidence if accessible. Where audio is not checked, disclose uncertainty once at the top. A page containing named turns is not proof that identities are correct. Keep the original raw transcript available.
- **QA distinctions:** HTML inspection can establish source structure, word count, anchors and content; it does NOT establish desktop/mobile visual appearance. Never claim browser or screenshot QA without actually rendering the page. Inspect alignment and gaps visually wherever tools allow.
- **CSS:** Disable the legacy `.page-body .jump::after` pseudo-element for artwork-bearing pages at its underlying source/canonical layout rule. Do not stack new overrides. Keep 850px alignment, equal-width nav boxes, cream paper sections, and results after transcript.
- **GitHub:** Fetch current blob SHA before edits; update the correct episode file; refetch to confirm. Do not claim an update was made if it was not. Do not delete original hosted audio.

## Copy-paste handover prompt for a new chat
Continue my F.A.L.L.O.U.T. website. NEXT EPISODE: **[NUMBER]**. GitHub: `boleary1599-wq/fallout-podcast`.

FIRST fetch and read the current `EPISODE_MASTER_SPEC.md` from connected GitHub (currently v1.7). Follow it, not memory. Use Episode 31 (`episodes/podbean-72be194d2fc8c8.html`) as the APPROVED layout reference; Episode 6 is the visual benchmark; Episode 34 (`episodes/podbean-c72dc730fd0dbb.html`) is a recent worked example.

Find the exact target page, original Podbean audio, artwork, date, results and existing `transcripts/epNNN.txt`. Read the FULL transcript. If absent, acquire original audio and transcribe with Whisper small English if available, timestamp and correct confidently identifiable Fall names/song titles, then commit and verify the raw transcript; remove only temporary downloaded audio after verification. Handle this without asking me to move/download files if possible.

**ESSAY FIRST — DO NOT PUBLISH YET.** Choose a NEW, never-recently-used fictional Fall-inspired author byline for this episode (vary the type of name/title; see rotating-author rule). Write 1,500–2,000 ACTUALLY COUNTED words of original Quietus-level criticism using the transcript's ideas as the intellectual core, 4–8 thematic sections, mixed songs, musical specificity, Fall expertise, high/low cultural references, strange humour and no generic AI prose. Do not mention podcast hosts/discussion in the essay. Check factual claims; self-score against the Anti-Bollocks rubric, aim ≥85. **SHOW ME THE COMPLETE ESSAY AND WAIT FOR MY EXPLICIT APPROVAL BEFORE COMMITTING THE EPISODE PAGE.**

After approval, reuse Episode 31's approved structure: header/Patreon → four heads → white/yellow title → original Podbean player → correct artwork → three equal-width nav links → approved essay → full timestamped transcript → four matchups showing winners AND losers → back to top. One 850px centred column; matching cream/navy Georgia-style essay and transcript; no giant gaps; disable legacy `.page-body .jump::after` artifact without accumulating CSS patches.

Attribute all spoken passages to named speakers using conversational evidence, NOT arbitrary cycling; merge consecutive segments into readable turns; no anonymous turns or repeated uncertainty labels. If not audio-verified, disclose once at the transcript start and retain a link to the original raw transcript. Do not claim audio verification without listening.

Check actual word count, completeness, titles, results, links, original audio, artwork and source markup. Render-check desktop/mobile if tools permit; otherwise state explicitly that visual QA was not done. Commit through connected GitHub tools and refetch the updated file to verify. Report honestly what remains unverified.

## Current status at creation
Episode 30 is live but its implementation still has CSS patch accumulation. Its layout order was recently corrected to artwork → nav links → essay → transcript → results. A proper CSS consolidation/refactor and visual QA are NEXT TASKS, not already completed.

## ABSOLUTE ATTRIBUTION RULE — GUESS A NAME, NEVER A PLACEHOLDER (23 November 2026)
- When audio verification is unavailable, **make a best-effort contextual guess for EVERY turn**. The user explicitly prefers a plausible named attribution, even if imperfect, over any generic label.
- **NEVER publish “Recording”** as a speaker label. Equally forbidden: “Conversation”, “Unknown”, “Speaker”, “Speaker A/B”, “Unverified”, “Participant”, “Narrator”, or any similar non-person label. This prohibition applies to interim published pages too.
- Identify plausible names from the episode introduction and actual dialogue (Brendan, Phil, Ezra, Al and named guests as appropriate). Use direct address, response continuity and nearby context to make the strongest guess; don't mechanically rotate names or assign by elapsed time alone.
- Merge machine timestamps into readable conversational turns, retaining all speech. Use just the guessed name and timestamp on each turn. Put one short disclosure at the transcript beginning that attributions are contextual guesses, not audio-verified. Keep the raw source linked.
- **Before committing, reject any generated HTML containing generic speaker labels**, especially `class="speaker-tag">Recording`. A transcript with placeholder names is not finished and must not be presented as published/completed.


## EPISODE NAVIGATION AND ESSAY TITLE — 23 NOVEMBER 2026
- **Navigation must jump instantly.** Clicking Read the Essay, Results, or Read the Transcript should land directly at the destination, with no animated scrolling through the page. Avoid `scroll-behavior:smooth` in episode pages; explicitly use `html{scroll-behavior:auto!important}` when overriding the global stylesheet, and check any JavaScript anchor navigation also uses instant scrolling. Verify all three links.
- **Essay titles must be editorially distinctive, not generic restatements of the episode question or central thesis.** Present a compelling, specific title for approval with the essay. If the user rejects a title, change the heading only; do not silently rewrite the approved essay, subtitle or byline. Episode 39's revised essay title is “A Rhythm With Previous Owners”.


## SPEAKER ATTRIBUTION: HARD RULE — 23 NOVEMBER 2026 (USER-CORRECTED)
- **ALWAYS MAKE THE BEST CONTEXTUAL GUESS** at the identity of each speaking voice. This is the F.A.L.L.O.U.T. house rule. Use actual participant names (usually Brendan, Phil, Ezra, Al, plus verified episode guests); **never publish generic “Unverified speaker”, “Unknown”, or “Speaker 1” labels**. If audio diarization is unavailable, still guess from conversational context, and say once at the top that attributions are best-effort guesses rather than audio-confirmed.
- **DO NOT REPEAT A SPEAKER NAME ENDLESSLY** across unrelated passages, as happened when EP40 showed Brendan 191 times. Do not default every passage to Brendan or the previous named speaker, and do not mechanically cycle through four names. A long run of identical labels is a quality-control warning requiring a fresh review of turn boundaries and speaker evidence.
- **Use evidence to guess**: introductions, who is addressed, the immediately following answer, self-reference, distinctive opinions and speech patterns, responses and interruptions, continuity of an actual spoken turn, and the recording itself when available. When one person asks Phil a question, the next response is probably Phil, not the questioner. Identify and separate speakers when the dialogue changes; combine consecutive passages only when they really belong to the same person.
- **Music excerpts are not host turns.** Separate song clips, samples and lyrics from conversation, and label clearly identifiable clips as “Music excerpt” rather than repeatedly attributing them to Brendan. Do not use silence or arbitrary timestamp intervals as evidence of a speaker change.
- **Presentation:** show ONLY the guessed speaker name and timestamp on each spoken turn. One concise uncertainty disclosure at the transcript beginning; no per-turn “guess”, “estimated”, or “unverified” clutter.
- **Pre-publish QC:** inspect the distribution of names and multiple stretches of the transcript, especially the opening introductions and song clips. If the output is mostly one name or generic labels, STOP and correct it before publication. EP40's 191 Brendan labels and subsequent 209 “Unverified speaker” labels are both explicitly unacceptable. A published transcript must resemble the actual back-and-forth discussion, not a sequence of timed blocks with repeated labels.


## HEADING SCALE AND EXACT COLUMN ALIGNMENT — EP44 CORRECTION (24 NOVEMBER 2026)
- **Do not shrink the episode title or section headings when building a new episode.** Match the approved EP43 display hierarchy: hero title `font:900 clamp(40px,6vw,68px)/1.03 Impact,'Barlow Condensed','Arial Narrow',sans-serif`; essay and transcript main headings `clamp(32px,4vw,43px)`; internal essay headings `clamp(24px,2.8vw,30px)`; results heading `clamp(34px,4.5vw,50px)`. Keep responsive scaling and ensure no clipping.
- **Exactly one outer width rule for every major block:** the hero title, player, original episode artwork, three jump links, essay, transcript and results must share a single centered **850px outer edge**, not merely similar widths. Recommended parent: `width:min(850px,calc(100% - 36px));margin-inline:auto`; use `box-sizing:border-box` for all sections. Do not give child panels independent max-widths, horizontal margins or padding that change their outer edges.
- **Paper-panel parity:** essay and transcript use the same outer width, same cream background and same responsive inner padding (`clamp(22px,4vw,42px)`). The results panel may use navy/yellow but must retain the same outside edges. The navigation buttons occupy the same width as the artwork, with `minmax(0,1fr)` columns.
- **Speaker names must be legible headings, not tiny metadata:** approximately 16px bold on desktop, 15px on small mobile, with the timestamp on the same label. Body text remains about 17–18px.
- **Beware of inherited global CSS and `::after` decoration.** Disable the legacy jump-link pseudo-element when real artwork is present. Consolidate into one coherent page stylesheet rather than piling on overrides.
- **Before declaring visual completion**, compare the left/right outer edges of hero title, audio, artwork, navigation, essay, transcript and results on desktop and mobile, and compare heading scale with EP43. Inspect actual browser rendering where available; source-code inspection alone is not a visual test. If browser verification is unavailable, report that limitation explicitly.
- EP44 implementation reference: `episodes/podbean-71b3e88cd95ce2.html` (layout correction 24 November 2026); EP43 remains the approved visual reference.

## ESSAY STRUCTURE — TRANSCRIPT-LED THEMATIC CRITICISM (MANDATORY; EP43 LESSON, 24 NOVEMBER 2026)

**The transcript supplies the ideas; the songs supply evidence. NEVER use “one song = one section” as the default essay structure.** EP43 required a complete redraft because its apparently thematic headings concealed sequential mini-reviews of the four matchups. The approved EP43 revision is the positive model: an integrated argument about Faust, repetition, historical unease, cheapness/modernism, musical failure and creative disorder, with songs recurring across sections.

### Mandatory research and planning workflow
1. **Read the COMPLETE episode transcript before outlining.** Include the opening conversation, tangents, musical observations, disagreements, jokes, references, voting, and closing reflections. Do not work only from the episode blurb, the four song titles, or isolated search snippets.
2. **Extract a thematic evidence map FIRST.** Identify at least 4–6 substantial, episode-specific ideas that emerge from what the speakers actually discuss: musical mechanisms (rhythm, production, voice, repetition), aesthetics, contradictions, historical/literary references, cultural context, disagreements, unexpected digressions. For each idea, record which transcript moments and which *different* songs support, complicate or contradict it. Distinguish what the transcript actually says from the essayist's subsequent interpretation.
3. **Choose one original central argument.** Build an essay with 4–8 sections that advance, challenge or deepen that argument. Section headings must name **ideas, tensions, images or propositions**, not merely songs, song pairings, album names or rounds.
4. **Cross-pollinate the songs.** Draw examples from different rounds and eras *within the same thematic section* where they illuminate the same point. Revisit a song in a later section when it reveals a different aspect. A song need not receive its own paragraph, and the four matchups need not appear in voting order. Do not mechanically give every song equal coverage.
5. **Write connected criticism, not a listening diary.** Avoid the repetitive structure “Song A is… Song B is… winner is…” or sections that open with a song introduction followed by a miniature review and a verdict. The essay should read as a coherent piece of music criticism that could stand alone without the podcast's bracket format. Use the discussion's distinctive insights as the intellectual backbone, but do not turn the essay into host-by-host summaries or quote attribution.
6. **Bring in wider knowledge selectively.** The Fall's personnel, recordings, production, lyrics, performance history, other musicians, literature and cultural references should sharpen the argument, not decorate it. Check uncertain factual/discographical claims; do not invent quotes or assert that an interpretation came from the transcript when it did not.
7. **Preserve editorial texture.** Aim for substantial developed paragraphs, transitions, musical specificity, high/low cultural collisions, wit and an unmistakable critical position. Avoid generic introductions, artificial “on the one hand” balance, one-sentence paragraph chains and a perfunctory concluding recap.

### Pre-approval structural audit — FAIL the essay if any apply
- **One song per section:** the headings, section openings or paragraph sequence follow the four matchups or eight songs, even when headings sound abstract.
- **Eight disguised mini-reviews:** each song is introduced, described and discarded before the next one, without sustained comparison or thematic return.
- **Transcript as checklist:** the piece covers the named tracks but neglects the episode's most interesting actual conversations, contradictions, tangents or cultural references.
- **No real argument:** rearranging the song paragraphs would leave the essay's meaning unchanged; the sections are interchangeable rather than cumulative.
- **Unfounded specificity:** detailed historical, lyrical or production claims are presented as verified without support.
- **Template prose:** generic observations about Smith's genius, chaos, repetition or eccentricity could be pasted into any episode.

**Required self-test before showing the essay:** (a) Can the central thesis be stated in one or two precise sentences? (b) Do at least three sections use multiple songs/eras to develop a shared idea? (c) Do some songs recur in different contexts? (d) Could the section headings stand without the episode's track list? (e) Is there a distinctive transcript-derived insight that would not arise from song titles alone? If not, REWRITE BEFORE SHOWING OR PUBLISHING.

**Approval and publication:** Show the complete draft with an actual word count, await explicit approval, and then publish **the exact approved wording**. If the user requests a thematic redraft of an already-published essay, replace only that essay's HTML; preserve transcript, audio, artwork, results and page layout. EP43 (episodes/podbean-060024b605f855.html), revised 24 November 2026, is the reference example of the thematic correction.

## EP40 LESSONS — TRANSCRIPT AND SPECIAL-EPISODE QUALITY CONTROL (23 NOVEMBER 2026)
- **A plausible distribution of speaker names is NOT proof of correct attribution.** Do not use distribution balancing, forced alternation, arbitrary time gaps, paragraph length, or speaker rotation to make the transcript appear conversational. Always make the best contextual guess for each actual speaking turn, even if some speakers genuinely talk more than others.
- **Audit the opening introductions** to establish the real participants and their names, then inspect multiple later stretches including direct questions, answers, interruptions, and closing remarks. A question addressed to Phil followed by his answer must not be combined into one Brendan passage.
- **Preserve real conversational turns, not timed blocks.** Detect changes inside Whisper timestamp segments, split when speakers change, and merge adjacent segments when the same person continues. Do not merge unrelated speech merely because it falls within an arbitrary character limit.
- **Identify song playback separately from discussion.** Song lyrics and sampled audio must not be presented as spoken remarks by Brendan, Phil, Ezra or Al. Use “Music excerpt” for clearly identifiable playback, retaining the original timestamps and text where practical.
- **House style: always guess a specific speaker** from the episode's real participants, using the best available conversational evidence; never publish generic “Unverified speaker” labels. Include one brief disclosure at the top that attributions are best-effort when not audio-verified, not repetitive warnings on every turn. An informed guess is required, but an invented claim of certainty is forbidden.
- **Before publishing, run a transcript spot-check**: first five minutes, at least two passages from the middle, a music excerpt, the final five minutes, and any suspicious run of identical speaker names. Correct obvious speech-recognition errors, especially Fall song titles. Do not claim the transcript is audio-verified unless it was actually checked against the recording.
- **Special episodes have their own results structure.** EP40 is a second-chance/repechage episode, not a standard four-match episode. Display the actual qualifying selections, votes, automatic qualifiers, and eliminations supported by its transcript; do not invent four pairings to fit the normal template. Preserve the same visual style and the established essay → transcript → results order.
- **Do not treat a GitHub commit as visual verification.** Fetch the committed file to verify source changes; distinguish that from checking the rendered page. Keep instant section navigation, correct artwork, 850px alignment and approved essay wording.

## THREE NAVIGATION BUTTONS MUST BE HORIZONTAL — EP44 SCREENSHOT REGRESSION (24 NOVEMBER 2026)
- The **Read the essay | Results | Read the transcript** navigation must be **one horizontal row of three equal-width buttons**, never a vertical stack. This is a site-wide design invariant, including on mobile; reduce label font and gap on small screens rather than changing to one column.
- Use a three-column grid with sufficient specificity to override legacy global CSS: `.archive-page .jump{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}`. Ensure buttons do not have inherited `grid-column:1/-1` or `width` rules that force stacking. Disable the legacy `.jump::after` pseudo-element.
- Verify the actual browser screenshot, not just CSS source. The EP44 screenshot on 24 Nov exposed a regression caused by a mobile single-column media query. Do not reintroduce that rule.

## EP44 ROOT CAUSE: MASTER 55 FLEX OVERRIDE (24 NOV 2026)
- A screenshot and source audit revealed `styles.css` **MASTER 55** forces `body :is(.page-body .jump, .archive-page [class$="-jump"], .archive-page .jump){display:flex!important;flex-wrap:wrap!important}`. This higher-specificity global rule defeats the episode's `.archive-page .jump{display:grid!important}`, so three navigation links stretch into three vertical rows. **Do not treat this as browser cache.**
- For existing pages, override the rule with a genuinely more specific selector, e.g. `body main.archive-page nav#ep44-navigation.jump{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}`. Keep three equal columns on every viewport and reduce font size on mobile.
- Long-term fix: refactor MASTER 55 into a consistent three-column grid across all episode layouts after auditing pages; avoid globally forced flex for the three-link navigation. Confirm computed `display:grid` in the browser, not merely the presence of CSS in the source.

## EP47 TRANSCRIPT LABELS, QUOTED ESSAY TITLES AND FOOTER (24 NOVEMBER 2026)
- Do not let lyric recognition or music playback spill into a labelled conversational turn. Review transitions at the beginning and end of songs and remove machine loops from conversational passages only after verifying against the source; preserve the full original transcript file.
- For essay titles, prefer a compelling, accurately quoted line from the episode when it fits the essay's argument. EP47's `Still Pulling So Much from The Fall` adapts the guest's reflection at ~78:13. Do not invent quotations or attribute them to an individual without verification.
- Bottom `BACK TO TOP` and `ALL EPISODES` links must be a separate consistently styled footer navigation with visible contrasting navy/yellow buttons, not an unstyled paragraph. Ensure the back-to-top anchor points to `#top` on the page and does not inherit unreadable global link styles. Verify visually, especially after the results panel.

## SPEAKER ATTRIBUTION MUST NOT BE EVADED — EP47 REGRESSION (24 NOVEMBER 2026)
- User explicitly requires **speaker names** in published transcripts. Never replace them wholesale with `Discussion`, `Conversation`, `Unknown`, `Speaker unverified`, or similar generic labels. The neutral-label workaround was rejected after EP47 screenshots.
- Use episode cast and conversation cues to assign **best-effort named speakers**, marking uncertainty once in the transcript introduction rather than on every turn. Do not present inferred attributions as verified facts. Where audio is available, audio-check ambiguous exchanges before claiming final accuracy. EP47 cast is Brendan, Phil, Al and guest Brian Turner; do not arbitrarily rotate in absent hosts.
- Segment by actual conversational changes: one named speaker and timestamp per turn; merge adjacent consecutive fragments from the same speaker, but never combine obviously different speakers in a single paragraph. Use short passages where necessary until audio verification is possible.
- Suppress clearly spurious ASR loops such as EP47's opening `brush brush brush` from the **published readable transcript**, retaining the original source transcript file unchanged. Distinguish these from genuine repeated lyrics, which should not be silently altered.
- Treat screenshots showing `Discussion` or nonsensical transcription loops as blocking QA failures, not cosmetic issues. Do not describe a transcript as complete speaker-edited unless changes have been checked against audio.

## ACTIVE TRANSCRIPT TURN RULE — PRIORITY OVER HISTORICAL NOTES (24 NOV 2026)
- **ONE SPEAKER, ONE LABEL PER CONTINUOUS TURN.** If consecutive source passages have the same actual speaker, merge them and display the name and first timestamp ONCE. Do not repeat a name because a machine timestamp, arbitrary passage limit, or paragraph boundary occurred. If the same speaker continues for a long stretch, use paragraphs inside the same named turn instead of repeating the label.
- Split only on an actual change of voice (or an identified music excerpt). Preserve every spoken word in order and never merge different speakers just because the generated names happen to match; audit attribution against the dialogue/audio first. Never use arbitrary 6-, 14-, 18- or 22-segment caps to force new speaker labels.
- **This is a hard pre-publish test:** count adjacent same-name transcript blocks and reject publication if any remain. The source transcript and visible reading version are different: do not delete source segments when merging their display.
- **Bible maintenance:** consolidate rather than append new duplicate instructions. If historical notes conflict with the active requirements, the active requirements take precedence. Avoid growing this bible with episode-specific workaround logs; maintain a short canonical checklist separately from archival incident notes.


## Mandatory fast transcription workflow (24 November 2026)

- For missing transcripts, use **MLX Whisper Small on Apple Silicon** (`mlx-community/whisper-small-mlx` via `mlx_whisper`), not the standard CPU Whisper CLI. Previous successful batch runs reportedly took approximately 2–5 minutes per episode; actual duration varies.
- Check existing archives and repository first. Reuse downloaded audio, existing MLX environment and cached model; verify paths rather than assuming them. Preserve timestamps and verify the complete transcript before committing.
- Do not silently fall back to standard CPU Whisper or start a multi-hour transcription. If MLX is unavailable, explain the blocker before proceeding.
- Prefer direct Mac-to-GitHub transfer of verified transcripts rather than repeated manual uploads. Do not claim that the transfer pipeline is operational until tested.
- This rule supersedes any earlier generic instruction to use Whisper Small for local transcription.


### Verified local workflow — EP48, 25 November 2026

The existing environment at `$HOME/Downloads/fallout_website 14/.venv/bin/python` successfully ran `mlx_whisper.transcribe` with `path_or_hf_repo='mlx-community/whisper-small-mlx', language='en', verbose=True` under `caffeinate -i`, writing timestamped segments to a text file. EP48 (79 minutes) completed in approximately five to six minutes. GitHub CLI is now installed and authenticated on the Mac; direct transfer was verified by fetching `transcripts/ep048.txt` from GitHub (942 lines). For new transcript paths, use `gh api --method PUT repos/boleary1599-wq/fallout-podcast/contents/transcripts/epNNN.txt -f message='Add MLX Whisper transcript' -f content="$(base64 -i "$TRANSCRIPT" | tr -d '\n')"` with the correct episode number and local file path. Check for existing remote files before writing; never overwrite without checking the existing blob SHA. Combine local transcription and transfer into one command where feasible. No manual upload required. Verify remote transcript before deleting temporary audio.


## Mandatory sentence-continuity attribution audit — 26 November 2026
- Reconstruct sentences across Whisper timestamp fragments before assigning speakers. Timestamp fragments are not speaker turns.
- Inspect BOTH sides of EVERY speaker boundary in a second pass. Move the boundary to the actual conversational handover, using questions, replies, direct address and grammatical continuity. Never switch labels halfway through a sentence unless a genuine interruption is supported by the recording or text.
- Sentence continuity takes precedence over approximate timestamp cutoffs. If a fragment finishes the previous speaker's sentence, attach it to that speaker; timestamp the new turn at its actual or best-estimated start. Merge consecutive turns by the same speaker.
- Preserve every spoken word; do not invent punctuation or delete text merely to conceal a bad boundary. Best contextual speaker guesses remain permitted; disclose approximate attribution once. Audit all boundaries before publishing and distinguish text-based checks from audio-verified diarization.

- RETROSPECTIVE REQUIREMENT: Apply this audit to every previously published transcript, EP01 onward. Check mixed-speaker passages, erroneous Music labels, sentence continuity and redundant consecutive labels. Synchronise corrected attributed files with published HTML where present; preserve raw transcripts, essays, artwork and results. Record per-episode corrections and distinguish screening from completed manual boundary review.

- Transcript visual standard: no yellow or other vertical speaker borders, boxes or shadows. Use cream paper, navy text, aligned speaker labels and subtle horizontal separators only. Applies to the entire archive.

- Visual regression check: inspect shared styles.css and episode-local CSS for inherited border-left rules, including :has() and !important overrides. Verify the deployed transcript after a hard refresh; source inspection alone is not visual verification. Shared stylesheet fix committed 26 November 2026 (bf7b92d481c5c1fdd1429fc1bd8c22c2a0fb6aa5).

- Long speaker turns must contain natural readable paragraphs, usually 60–120 words, breaking at complete sentences or clear changes of thought. Keep one speaker label and timestamp per continuous turn, not per paragraph. Never split mid-sentence merely to meet a length target. Preserve wording and add visible paragraph spacing. Check long turns in all existing episodes as part of retrospective QA.

## Mandatory essay title selection
- Extract a shortlist of the strongest distinctive, witty or evocative phrases actually spoken in the episode transcript, with timestamps. Choose the best quotation that also captures the essay's central argument. Avoid generic academic titles. Verify the wording against the source; do not invent quotations or silently rewrite them. Show the strongest candidates when seeking essay approval.


## Current checkpoint — EP51 (27 November 2026)
- Provisional source transcript uploaded to `episodes/podbean-3e44bc65ca3df7.html` in commit `f1f5b2161e24678f1fb165d9513d24d535688fcc`; all 566 source segments verified in repository. Raw transcript retained. Approved essay inserted unchanged (2,165 words, five sections, Neville Counterpane) in commit `ec27cb029c3d6b87494acbf85fb947e52f97d73f`; repository readback verified and transcript unchanged. Approved length exceeds usual 2,000-word ceiling; retained rather than silently cut. Canonical layout and four results installed using EP50 implementation and EP6 visual reference in commit `0dd39de9ce9bcc59dd3580b82614f2fc239b060d`; repository readback confirms essay and transcript preserved. Live visual verification, speaker attribution, punctuation and paragraph continuity remain pending. Not Bible-approved.

- EP51 speaker pass: commit `27d8217aa8794daeeefcacc6f3ca2213b08c9b1f`, verified repository readback. All 566 source segments retained in 110 contextual named turns, adjacent same-speaker segments merged, selected recognition errors corrected. User explicitly authorises guessing names. Single attribution disclaimer; intra-segment speaker boundaries, residual recognition errors and live rendering still require QA.


## Current checkpoint — EP52 (27 November 2026)
- Approved essay **Sodomised by Presumption**, six thematic sections, 2,203 words including headings, retained unchanged despite normal length ceiling. EP51 canonical layout reused, four results and provisional transcript (854 source segments, 47 contextual blocks) published in commit `6f09761b92d98d882f1de7c60d33e54b7f490a74`; exact repository readback verified. Raw transcript unchanged. Speaker boundary and music separation audit, punctuation, independent Archer/Pixies fact check, EP6 visual comparison and deployed rendering remain pending. Not full Bible sign-off.


## Editorial sourcing rule — 28 November 2026
Critical essays must be approximately 90% grounded in the actual episode transcript (arguments, listening observations, disagreements and interpretations), with at most approximately 10% additional editorial insight and contextual references. Prefer relevant popular-cultural references, with high-cultural references where genuinely illuminating. Integrate them throughout rather than bolting them on. Never invent transcript observations or pad with name-dropping; maintain thematic cross-track structure and critical independence. The ratio is an editorial target, not a mechanical word count.


### EP53 checkpoint — 28 November 2026
Approved essay and canonical layout published; four results and contextual transcript uploaded. Opening and closing exchanges refined, including split timestamps and music markers. Remaining middle-section speaker attribution, punctuation and music separation require review; browser visual QA outstanding. Do not mark final Bible-standard until checked.

EP53 follow-up: middle voting exchanges refined, additional music markers and aligned speaker/time headings added. Source readback verified; attribution remains contextual and full audio/visual QA outstanding.


### EP54 checkpoint — 28 November 2026
Approved essay The Sound of a Man's Integrity Dying by Mere Pseud Mag. Edward published with canonical layout and four verified results at episodes/podbean-6f86845dc87b64.html. Source readback verified. Raw transcript linked; speaker attribution, transcript formatting and browser visual QA pending.

EP54 transcript pass: 1132 source segments processed into 93 contextual speaker/music blocks; original timestamped source retained. Selected recognition corrections and paragraph formatting applied. Exact repository readback verified. Intra-turn speaker changes, remaining recognition errors, music boundaries and deployed browser rendering still require independent QA; provisional attribution, not final sign-off.


### EP55 checkpoint — 28 November 2026
Provisional transcript uploaded to episodes/podbean-a6874800513fc6.html; 1542 source segments processed into 48 contextual blocks, original source linked. Album overview replaces showdown results. Essay pending. Detailed attribution, punctuation, music boundaries and visual QA outstanding; not Bible-standard sign-off.

EP55 attribution follow-up: reviewed 15:18–26:55 against source, added contextual speaker changes and archive interview label. Later blocks still need review. Mandatory QA: individually review every speaking turn longer than two minutes; never split arbitrarily or certify unresolved attribution.

EP55 later dialogue review: 130 blocks after contextual review of 35:00–80:37, with archive awards audio separated and Tim's written contributions identified as readings. Remaining long speech blocks: [{"speaker":"Phil Rigby","start":"11:16","seconds":130},{"speaker":"Phil Rigby","start":"35:17","seconds":138},{"speaker":"Brendan","start":"67:17","seconds":122},{"speaker":"Ezra","start":"71:39","seconds":128}]. Exact repository readback verified; audio attribution and music boundaries remain provisional.

EP55 essay published: The Texture of When Drugs Go Wrong, by fictional Dr. Buckminster Letter, 2123 words including six thematic headings. User requested 85/15 transcript/context target for this essay (editorial estimate). Cross-album structure refined; transcript preserved exactly and original audio, anchors, albums and footer checked. Repository readback verified; deployed rendering and audio-based attribution remain unverified.

### EP56 checkpoint — 28 November 2026
Published Imperfect in the Best Way by fictional J. Crackerfactory (1952 words, six thematic sections), title from source 16:24, four results confirmed by final recap at 60:29, and 1073 source segments grouped into 197 contextual speaker/music blocks. Exact repository readback verified. Long-turn screen: ["26:11"]. Source retained; audio verification, fine-grained punctuation and speaker boundaries, original artwork confirmation and live visual QA remain outstanding.

EP56 follow-up: corrected four missing music boundaries and reviewed 26:11 long-turn flag; exact page readback verified. Contextual attribution and live rendering still provisional.

EP56 Bible audit: restored separate italic deck, reduced essay headings to three, rebuilt transcript from all 1073 timestamped segments with 197 contextual blocks and nine music windows. Remaining >120s flags: [["26:11","Brendan"]]. Exact repository readback verified. Audio and visual verification remain outstanding; contextual labels and ASR punctuation are provisional.

EP56 approved redraft published: 1807 prose words, three cross-track thematic sections; exact approved essay readback verified. Transcript: manual opening dialogue/punctuation correction and automated whole-transcript capitalisation/end punctuation pass. Original raw transcript retained. Remaining sentence-level punctuation, uncertain ASR, music boundaries, attribution and visual QA not fully verified. Do not equate automated punctuation with complete copyedit.

### EP57 checkpoint — 28 November 2026
Canonical layout and provisional contextual transcript published at episodes/podbean-554796452b39ff.html; 1203 raw segments retained in 143 blocks, exact repository readback verified. Essay pending. Long guest narrative and other long turns require sentence-continuity review, music separation, detailed punctuation and audio attribution; generic early artwork not episode-verified. First two results provisional pending external adjudication. Not final Bible approval.

EP57 long-turn audit: 02:12 guest introduction retained as sustained monologue with paragraph breaks; 46:42 guest anecdote continuous until approximately 53:24, subsequent host/guest exchanges split; 70:45 discussion split at contextual interjections. Exact readback verified. Audio attribution and sentence punctuation remain provisional. Essay draft pending approval.

EP57 approved essay published: Learning How to Hear All Over Again, Professor Neville Strongpot, 1898 prose words, two thematic breaks. Approved text retained exactly; transcript/results unchanged. Editorial estimate 91/100 and 90:10 source balance, not independently measured. Exact repository readback verified; live visual, audio attribution, artwork and results QA remain outstanding.

### EP58 checkpoint — 28 November 2026
Published provisional contextual transcript and confirmed closing-recap results at episodes/podbean-84835e2366f8b7.html. 1296 raw segments mapped into 119 blocks, including 11 music windows. Exact repository readback verified. Original source linked. Contextual attribution, music boundaries, ASR punctuation and long turns require further QA; generic artwork and deployed rendering unverified. Essay pending.

EP58 approved essay published: A Quick Trip to the Ice House, fictional Gregor Bloedel, 1927 whitespace-counted prose words, no internal headings. Approved wording retained; editorial 95/100 and approximately 90:10 source balance. Corrected browser title, instant scroll CSS and canonical transcript class; limited obvious ASR corrections. Page commit db8953f4494c931b89c8148f7153764a09f14d40; exact repository readback verified. Remaining: archive-wide byline uniqueness, detailed speaker/ASR/music audit, original artwork and deployed visual QA. Approved length retained even if above normal ceiling.

EP58 consistency audit against EP55–57: removed extra transcript wrappers, aligned results to parent width, restored two-button footer as EP55/56 and Bible require, corrected selected proper nouns. Essay unchanged, 119 transcript blocks retained. Page commit e8592a01cef275ea041ff088bc74a8467d4636eb; exact readback true. Sentence-level punctuation, attribution and rendered visual QA remain outstanding.

EP58 punctuation screening: targeted common recognition corrections and heuristic sentence boundaries in 106 paragraphs (233 boundary insertions). Commit 68ee9fda7dd2a4483991845e234a235ed025e262; exact readback true. This is a conservative automated pass, not a full manual copyedit; uncertain words, punctuation and speaker boundaries remain. Essay and results preserved.

EP58 comparison against EP55–57: matching transcript wrappers, aligned labels and footer; 44 paragraphs initially exceeded 120 words. Added 31 paragraph breaks at existing sentence boundaries; 15 long paragraphs remain. Commit 8084d441736c960d721a86d951b1872715117026, exact readback true. No speaker labels or essay/results changed. Manual punctuation and attribution, live rendering remain outstanding.

EP55 retrospective comparison with EP56 and Bible: 146 paragraphs received conservative heuristic punctuation or selected ASR fixes; 26 paragraph breaks at sentence boundaries, 18 paragraphs over 120 words remain (previously 40). Speaker labels, essay, results and layout unchanged. Commit 31ca356a9d146acddf278824b478dc2c6e449374; exact readback true. Manual punctuation, audio attribution and rendered QA outstanding.

EP58 targeted conversational repair: corrected opening question/answer boundary at 00:39 and 02:25 exchange; rejoined selected broken sentence continuations and corrected recognisable music names. Commit 29112fcf9682204586334a7da72f2defeb90e1fd; exact readback true. Longer mixed-speaker passages still require contextual/audio review; do not treat heuristic paragraphing as final copyedit.

### Mandatory transcript sense check

- Every sentence or meaningful spoken fragment must make sense in its immediate conversational context. Correct spelling and punctuation alone are insufficient. Read each turn as dialogue, checking meaning, syntax, references and continuity with neighbouring turns.
- Preserve natural spoken English, regional dialect, slang, swearing, repetitions, false starts, unfinished thoughts, interruptions, jokes and intentional absurdity. These are legitimate exceptions to formal grammar, not excuses for unintelligible recognition errors.
- When wording makes no sense, revisit the original timestamped source and audio where available. Correct obvious recognition errors using context; never invent missing dialogue or silently rewrite a speaker's argument. Mark genuinely unrecoverable words [unclear] rather than publishing meaningless guesses.
- Establish speaker boundaries before reconstructing sentences, then paragraph at natural changes of thought. Do not chop clauses mid-sentence or combine questions and answers under one speaker.
- Final QA: read every turn for intelligibility and conversational continuity. Unresolved substantial nonsense or mixed-speaker passages prevent full Bible approval. Apply retrospectively to existing episodes, beginning with EP58.

EP58 sense-check pilot: manually edited 65:15–68:10 against timestamped raw source; separated contextual speaker guesses and marked unrecoverable wording. Exact page readback verified. Remaining episode-wide sense and audio attribution QA outstanding. Commit 34c532a67912d2a8bb31a2b2ac9fe37a95b741f2

- Sentence reconstruction must cross original ASR segment and existing HTML paragraph boundaries. Read across every paragraph break to check whether a clause continues. Example EP58: ‘Shaun Ryder is the obvious one to zone in. / Over the Mondays but. I've loved the guitar stuff…’ is likely one sentence: ‘Shaun Ryder is the obvious one to zone in on with the Mondays, but I've loved the guitar stuff…’. Contextual reconstruction is provisional until audio checked.

### Archive-wide retrospective intelligibility audit

All previously published transcripts require renewed QA under the mandatory sense-check standard. Existing publication status does not imply editorial approval. Work episode by episode from the earliest published transcript, retaining EP58 as the known regression example. Read the complete raw source alongside the published dialogue; establish speaker changes, reconstruct intelligible sentences across ASR and paragraph boundaries, preserve dialect and deliberate irregularity, and mark unrecoverable wording. Preserve essays, artwork, results and navigation. Record per-episode audit status, unresolved audio-dependent issues and verified commit. Do not mark an episode passed solely on automated checks. Initial status: archive-wide audit pending; EP58 partially repaired, not passed.


### Retrospective transcript audit checkpoint — 29 November 2026

The archive-wide retrospective intelligibility audit has begun. The persistent per-episode tracking source is [TRANSCRIPT_AUDIT_REGISTER.md](TRANSCRIPT_AUDIT_REGISTER.md). Initial batch: the first five published **F.A.L.L.O.U.T.** transcripts, EP01–05, have been identified and structurally screened, but **none** has passed the new sentence-sense, contextual speaker-boundary, full-manual-read and audio-dependent standards. The first three published F.A.L.L.O.U.T. pages are `episode-1.html`, `episode-2.html`, `episode-3.html`; the fourth and fifth are `episodes/podbean-a1654b7a062867.html` and `episodes/podbean-0db20e5a0eef7e.html`. Some Podbean page transcript links refer to a nonexistent `source-transcripts/` directory; original sources must be recovered before final correction and sign-off. **Important mixed-feed trap:** `transcripts/ep001.txt` contains an OUT/OFF Blur transcript, not F.A.L.L.O.U.T. EP01. Preserve original transcripts and all essays, results, artwork and navigation. Keep EP58 as not approved pending its own full retrospective audit. Continue from the detailed register.


### Source recovery and EP01 repair checkpoint

EP01 opening: nine targeted recognition corrections committed in `27e17af9d768c51b18ea689063f4410b90b7ab44`; exact repository readback verified. Contextual corrections only; speaker boundaries, timestamps, complete manual review and live rendering outstanding. EP01 remains NOT APPROVED. Numbered raw files EP001–003 are Blur, not Fallout; EP005 is confirmed by its opening to match Fallout EP05. EP004 source identity not yet confirmed. Proceed with recoverable EP05 source while locating missing earlier sources. No essay or results changes.


EP05 partial repair: restored original source link to `transcripts/ep005.txt`; manually reconstructed opening through 02:22 into seven contextual Brendan/Phil turns using raw timestamps, corrected selected recognition errors throughout transcript. Commit `1aebcc85898d9bccc5926373305c673f9cb5d17e`; exact readback verified. Remaining dialogue, paragraphing, audio attribution and live QA outstanding; NOT APPROVED. Original source and non-transcript sections unchanged.


### Manual EP01–05 attribution batch (partial)

Targeted opening/contextual speaker boundary repairs, exact repository readback verified: EP01 `9dce3335bf25391c255210a354c0d6db567b023a` (2 edits); EP02 `c91986bf5d2ad2f2209e1187fec806fa6fe8d974` (2); EP03 Podbean copy `cf523d3cfdb81a40977606b5973cbbe9354456ae` (2); EP04 `6a677c6972d3d163effd06bcf63e85ae935c6b87` (3); EP05 `c8d5861593f29cb228f21b4bc09bc318c16f9208` (3). All contextual, not audio-verified. No invented timestamps. EP03 root duplicate remains outstanding; full episode attribution, paragraph continuity and live rendering not verified. All five NOT APPROVED. Continue manual batches on user request, no hourly automation.


### EP06–10 targeted attribution batch

18 contextual opening repairs verified by exact repository readback: EP06 4 (`9a363473f17f4d463d8756424aeb888698d75ae4`); EP07 3 (`44af37334a4e11fe6b5477dacb9f8b69f443dba0`); EP08 4 (`abf3e691470d73da59045c4b9537666fd6b1ed7e`); EP09 4 (`3be87b77f649977c3522a7f5115e798f914a2762`); EP10 3 (`7308e7ecd640061885cf10635af394618598e712`). Separated explicit question/answer boundaries and joined selected interrupted sentences. No audio verification, complete episode review, or live rendering verification; all remain NOT APPROVED. Non-transcript content unchanged. Next manual batch EP11–15.


### EP11–15 targeted attribution batch

EP11: 6 edits, commit 699de004ff27f63b81d48e65ae56f925851502b8, exact readback true.
EP12: 4 edits, commit 3072c8c6932cb6c810c1154f85088488fe80f791, exact readback true.
EP13: 2 edits, commit 3d77cb37d1ad4900e9068d7f1f38e584b789aee7, exact readback true.
EP14: 4 edits, commit d6f524b1f75462c3e23b2754b3d9fac92afa11e0, exact readback true.
EP15: 3 edits, commit a1c39fdc2fa3c3106f092a1161ee6161613c56bc, exact readback true.
Contextual opening repairs only, including absent Ezra in EP12 and guest Martin in EP11. No audio or live rendering verification; full manual audit outstanding. EP13–14 legacy styling/timestamps remain outstanding. All NOT APPROVED. Next batch EP16–20.


### EP16–20 targeted attribution batch

EP16 6 edits (328b6ddb5dd7c664159b784b7eb1a309a95b0cf1); EP17 2 (f57b31a09e5b56a805d2767b7904b6b00ac8fc16); EP18 1 (8ab512ddb0a982e6db8ba0349cbb4fb1d8b9584d); EP19 10 (21d5612304390337b179b6a3cc7006404ca91685); EP20 6 (91eaddc1b042b9786c9dce85ac3573814b885402). Exact readback verified except EP19, where targeted label recheck returned true. Mixed voices within blocks remain; contextual labels only, not audio verified. EP18 spoken episode number discrepancy requires source check. All NOT APPROVED; live rendering and full audit outstanding. Next EP21–25.


### Retrospective transcript audit checkpoint — EP21–25 (29 November 2026)
The transcript container discovery failure was resolved: use per-episode `id="epNN-transcript"` sections and `epNN-turn` / `epNN-speaker` / `epNN-time` markup, not legacy `id="transcript"`. Four targeted contextual opening fixes in EP21, EP22, EP24 and EP25 were committed and exact-readback verified; EP23 has 112 timestamped blocks with no speaker attribution and remains untouched. None of EP21–25 has had a full sentence-level audit or audio-verified attribution and **none is Bible approved**. See TRANSCRIPT_AUDIT_REGISTER.md for exact commit SHAs and outstanding requirements. Keep new episode production paused.


### EP23 contextual attribution checkpoint — 29 November 2026
Split 12 original timestamp chunks into 28 named dialogue turns (16 additional turn boundaries); original timestamps retained only on first subturn. Contextual attribution, not audio verified; 100 original chunks remain unattributed. Commit aa92b4ec7eb3202793b6a1aa2392cea7ce006534 readback verified. EP23 remains unapproved; continue full attribution and intelligibility review before advancing. New episode production remains paused.


### EP21–25 continued opening reconstruction — 29 November 2026 (supersedes earlier limited opening checkpoint)

The original timestamped transcript files were recovered for all five episodes: `transcripts/ep021.txt` through `transcripts/ep025.txt`. Original Podbean audio URLs are present in the episode HTML. The source transcripts are timestamped Whisper text; this work uses contextual speaker inference, not audio-verified diarization.

- **EP21:** Rebuilt the opening from 54 original timestamp segments into 16 contextual turns, separating Brendan, Phil, Ezra, Al and guest Stevie D. Commit `a15f610878bd02c3f564b8caad0ba66f25667404`; exact file readback verified. This is an opening repair only.
- **EP22:** Rebuilt the opening through approximately 03:46, separating the panel introduction and Tim III exchange into contextual turns. Commits `3d4338f50139bb49caa8878b6f83a2e151b94f91` and `0861d0b78359ba9eab7ff07730f4f772a834a17d`; final readback SHA `952cc74f5286c22e9ea6fe09d1d3a114dad8e68a`. Some speaker boundaries in the opening still need closer review; not audio verified.
- **EP23:** Rebuilt opening dialogue through 04:45 from 51 timestamped source segments, creating contextual turns for Brendan, Phil, Ezra, Al and guest Psy. Commit `218c7bb123709e0f351d99f93baf2672bb3128fc`; readback SHA `9a3cf9d936afaa23ced7adc3769f180053265769`. This supersedes the earlier statement that EP23 remained wholly untouched: 100 later source chunks still require attribution/review.
- **EP24:** Rebuilt the opening dialogue through 01:40, splitting the host prompt from Phil's story and separating the initial Phil greeting. Commits `49cdf5b50ba4c4345bb21fd506d285d4380c8aaa` and `7937be6862db0df668062bf0f111d22bb6b1ba9e`; final readback SHA `93b9a95f04cd9cde269920bd3004a0df6564f17e`. Contextual, not audio verified.
- **EP25:** Rebuilt the opening through 02:24, separating the panel introductions and Al's boiler anecdote from the host. Commits `86d5992f49ca919d3d7e7801579c4e9a81b965cd` and `e5f39ddb5e61cce7dc17ac29dfd7d028360cc977`; final readback SHA `acf4be0ca44c17f2078f2e3f952c3e3498e1e5f2`. The noisy 00:00–00:28 material remains uncertain and was not reconstructed beyond the existing machine transcript.

**Scope and status:** These are targeted opening reconstructions, not full audits. The remainder of EP21–25 still requires complete sentence-sense review, speaker-boundary reconstruction, long-turn checks, recognition corrections, music separation and punctuation. Audio attribution and live browser rendering have not been verified. Essays, artwork, results and navigation were preserved. All five episodes remain **NOT APPROVED**. New episode production remains paused. Continue the full manual review of EP21–25 before moving to the next batch.

### EP26–30 targeted opening repairs — 29 November 2026
{"ep":26,"count":8,"commit":"761061246d76c747d999f4548612b505612d7c38","verified":true}
{"ep":27,"count":3,"commit":"dbc3211c7b0b716722a21944af7440b43f485ae0","verified":true}
{"ep":28,"count":2,"commit":"22bc4b2ae4dc548a4ff042f4384f241b8bcb80d1","verified":true}
{"ep":29,"count":3,"commit":"81e4a242fc9eec0c08763cddd3235eaed78dc41b","verified":true}
{"ep":30,"count":3,"commit":"48f1efb1cfe3634acee586bb74ba0511cb7d8d3d","verified":true}
Original timestamped openings inspected for all five; contextual speaker guesses only, no audio verification. EP29 and EP30 spoken numbering differs from archive numbering. EP26–30 full intelligibility, paragraph continuity, attribution, completeness and visual QA outstanding; none Bible approved. EP21–25 full review also outstanding. New production remains paused.

### EP31–35 targeted opening repairs — 29 November 2026
EP31: 2 edits, e31489a41d621e4c6c87e7881518e302dc8c0703; EP32: 2, 9782b161c83ae54638931bd24fa178280d991836; EP33: 6, 635a05644e5a0ce2a52d7ea29ed62c3c31d5f406; EP34: 5, 069dd3bcd88a3c87a3b3ff6d912822cdcbc256d0; EP35: 7, 8ac0e05226c04f6a6d2253fc514b5abb23124f31. All exact readbacks verified. Original timestamped openings compared; contextual attribution only. Full sense review, markup/visual QA and audio attribution outstanding. No episode approved. Next targeted batch EP36–40.

### EP36–40 targeted opening repairs — 29 November 2026
37 targeted edits plus selected existing label changes: EP36 4 (433d1d37193fc2b694aecda4b1c372f96047c173); EP37 16 (5eb4d63adb46398abc3113e44109be8b16b3f71a); EP38 5 (8b459174fce74ff1bc9b24524e26863dbcdf44dc); EP39 8 (ee9143f45b4139cdfcb1aadf5d2c0394e913a53c); EP40 4 (3daf91a47f4cd17231e717655b54019b72d82299). All exact repository readbacks verified. Original openings compared. EP37 remains substantially unattributed and fragmented; adjacent same-speaker blocks and uncertain timestamps/wording require further review across batch. No full sentence-sense, audio or live visual approval. Next targeted batch EP41–45; new production paused.

### EP41–45 targeted opening repairs — 29 November 2026
25 targeted edits: EP41 6 (4fdf498a76b3bc7780153fbeac99ee6d67bad132); EP42 6 (b2852ccfdec46d91aab91925454f2a2ebb25fae5); EP43 6 (5eee182af4311c3283dd3b54afa96bcab0c1ea9b); EP44 3 (a0c0b36acdbed9f685a2e3f853f933f8792f1289); EP45 4 (31ddfd4eaffd280b63bddbdb57f329856eb548ae). Exact repository readbacks verified. Contextual opening repairs only; uncertain labels, repeated same-speaker turns, music and full sense review outstanding. EP43 corrected speech mislabelled as music at 02:22. No audio or live visual verification; no full approvals. Next targeted batch EP46–50.

### EP46–50 partial batch — 29 November 2026
[{"ep":46,"count":2,"commit":"831652d3448829098876ce5f3acea2be61e124c5","verified":true},{"ep":47,"count":2,"commit":"15e858684c26a6a98e22300f65674fe3d61cd21a","verified":true},{"ep":49,"count":3,"commit":"06ee8cd1171cc7be7f0c7a68154cbf0a37341664","verified":true},{"ep":50,"count":2,"commit":"509b9930c2eae9fb81aff68686362d4c4cf0248e","verified":true}]
EP48 not located in numbered index; deferred pending exact page identification. Contextual opening corrections only; EP47 raw opening has repeated ASR loop. No full audit, audio or visual approval. Next resolve EP48 then EP51–55.

### EP48 recovered; EP51–55 targeted repairs — 29 November 2026
EP48 located under E48 (music-note index badge), episodes/podbean-c21100b150d116.html. 22 edits total: EP48 5 (6741be7d9143bf3025093ded437325e7470bf9b6), EP51 2 (73af7b81454f4164faabe6d537feff71d4902822), EP52 4 (fc23296baa2f5ed76e4260344de532aa9aa668b7), EP53 4 (2fce21f89c0b9fa8afae058377d4e7159d8a7da9), EP54 3 (c8237c161969cb78584542171b669d9d8e8ce06a), EP55 4 (78d36dcdad04d1352cbecd74a9431f4fd6af2e1a). All exact readbacks verified. Contextual opening edits only; EP48 index badge and music passages remain outstanding; full sense, audio and visual checks not passed. Next EP56–58.


## Fall blog staging checkpoint — 29 November 2026
- Added unlisted first-listen review at `fall-blog/post-script.html` (Post Script, provisional; revisit after 2–3 further listens).
- Homepage `index.html` has a visually locked `#fall-blog-door` near the bottom. It deliberately has no link yet; unlock later by linking it to a future blog index.
- Important: GitHub Pages unlisted HTML is **not private or password-protected**. The draft URL can be opened by anyone who knows it; `noindex` is only a crawler request.
- Preserve the existing episode page layout and content. Future blog entries belong under `fall-blog/`.

## Fall blog working-draft update — 29 November 2026
- `fall-blog/post-script.html` now contains nine track-by-track first-listen note sections (35 paragraphs), followed by the thematic hot take. No ranking published; user will revise after two or three listens.
- `index.html` footer `#fall-blog-door` is clickable, opens an accessible native dialog and accepts the user-selected four-digit code to navigate to the blog draft. Wrong codes show an error.
- **Security caveat:** The code is checked in public client-side JavaScript. This is a playful door, not access control; the direct GitHub Pages URL remains publicly accessible. Do not describe the blog as private.
- Next checkpoint: verify live deployment and interaction in browser; later incorporate listening revisions and optional blog index.


## United States of America blog publication — 29 November 2026
- Added `fall-blog/united-states-of-america.html` with title “More Fuzz, Less Oompah-Pah: The American Psychedelic Nightmare,” fictional byline Perry Pierpont, essay, all 15 approved track reviews (10 LP tracks in original running order; 5 expanded-edition reviews), and personal ranking.
- Added `fall-blog/index.html` listing the new review and the existing Post Script draft.
- Updated the homepage 1599 door destination from `fall-blog/post-script.html` to `fall-blog/index.html`; the existing four-digit dialog remains unchanged.
- GitHub commits: review 782063aea5054d57fba41c9df732c5ce68c507c4; index a37db4247d5c2396621b072e2fa5d77a2e3c14df; homepage f5f52f745b3488d5ea6ee7c543b839e05b25eecf.
- Source readback verification required; live GitHub Pages deployment and browser visual QA not yet confirmed. The code is client-side only and is NOT genuine access control.


### EP55–58 structural recheck — 29 November 2026
All four indexed episode HTML files contain essays, named transcript turns and results/album discussion sections. Repository structural counts (turns / paragraphs over 120 words / maximum paragraph words): EP55 130/18/150; EP56 199/1/124; EP57 159/9/396; EP58 124/16/274. Opening samples show sentence-sense and speaker-boundary issues, particularly EP57–58. Counts are review flags, not automatic failures. EP56 has the fewest long paragraphs, not a full quality pass. No episode HTML changes in this recheck; audio, full editorial read and live visual QA remain outstanding. EP55 remains the latest completed targeted repair batch; EP56–58 still pending targeted repairs. No new Bible approvals. New production remains paused.


### EP55 individual Bible inspection — 29 November 2026
Page episodes/podbean-a6874800513fc6.html inspected against master specification. Canonical HTML order, header/Patreon, banner, split title, audio/artwork elements, three navigation anchors, named turns, source link and album summary present. Era special uses Albums rather than competitive results (editorial exception proposed). Essay prose 2,105 words excluding headings/byline; six thematic headings, no deck; trim to range and review fidelity/Anti-Bollocks before approval. Transcript 130 turns, 18 paragraphs over 120 words, maximum 150; raw and published closing timestamp 80:37. Sampled opening and ending show broken sentence boundaries and recognition errors (Dower/dour, The Honest Tribble/The Unutterable, I are missing when a/Are You Are Missing Winner). Full source coverage and audio attribution not established. Three inline style blocks; visual rendering and shared CSS/JS effects not verified. NOT APPROVED. Inspection only, no episode page changes. Next: targeted essay edit for user approval and complete transcript sense review.


### EP55 essay quality decision — 29 November 2026
User accepts modest excess above 2,000 words where transcript-grounded and editorially strong. Retain EP55 essay at 2,105 prose words; no automatic trim or restructuring. Full published essay read and targeted original source cross-checks support central observations (09:25 drugs texture; 15–17 Bowie; 36:41 Nagle/Wilding; 52:47 Death in Vegas; 54:07 Lynch; 56:39 Joy Division; 58:15 microwaves; 58:23 festivals; 72:27 attribution). Burroughs/Björk/Shaggs appear editorial additions. Provisional Anti-Bollocks editorial score 89/100 (23/25,18/20,18/20,14/15,8/10,8/10); not a measured source-fidelity ratio or independent external fact verification. Essay recommended for retention; transcript and visual QA still outstanding. No episode HTML changes.


### EP55 follow-up transcript repairs — 30 November 2026
13 targeted replacements committed (8b4b6100ab6e8ee1292c6b4978aced4c56b1bc69) and exact readback verified. Essay unchanged. Opening/closing sentence boundaries and obvious title/name recognition errors corrected. Not a complete transcript sense or audio audit; remaining paragraphs and attribution require review. No full approval.


### EP56 individual inspection and targeted repairs — 30 November 2026
Essay Imperfect in the Best Way retained, 1,820 words including deck excluding headings/byline; editorial Anti-Bollocks 91/100, qualitative not measured fidelity. Full essay read, targeted source checks support Glastonbury, fruit machine, Red Crayola, Gainsbourg, Granada, Coil, bagpipes and Hazlewood references. All four results match closing source 60:29–37. Canonical HTML order present. 7 targeted transcript replacements committed (8dddcca822ec6df07e8052b198af38492858bdcf), exact readback verified; essay/results unchanged. 199 turns, one paragraph over 120 words before repairs. Contextual corrections only, no audio or full coverage/sense or live visual verification. No full Bible approval. EP57 next.


### EP57 individual inspection and targeted repairs — 30 November 2026
Essay Learning How to Hear All Over Again retained, 1,916 words including deck excluding headings/byline. Full essay read; opening guest anecdote and critical observations source-checked selectively. Editorial Anti-Bollocks 90/100, qualitative. Opening seven turns reconstructed contextually, plus 7 further recognition/boundary replacements; commit 3dc9947de06c3343aba20ae918534113d5e2c89f, exact readback verified. Some opening wording remains uncertain; no audio verification. Closing 93:56–94:08 confirms Gibbus Gibson and Shake-Off, but Dead Beat Descendant and How I Wrote Elastic Man are explicitly provisional pending adjudication; existing results caveat retained. Full transcript sense/coverage, long paragraphs and live visual QA outstanding. No full approval. EP58 next.


### EP58 individual Bible inspection — 30 November 2026
Full essay read: A Quick Trip to the Ice House, 1,943 words including deck excluding headings/byline. Editorial Anti-Bollocks 90/100; retain. Targeted source checks confirm Mutsumi, US Maple, Mifune, Lovecraft, Country Teasers, Hatfield and Will Oldham; strict 95% source fidelity not established, Nommos/Stockhausen/Camberwick references need closer checking. Canonical markup order and intended 850px/cream panels/navigation gap safeguard present; three inline styles, no browser visual QA. Four results confirmed at 80:42–80:50. Transcript 124 turns, 16 paragraphs over 120 words, maximum 274, eight unclear markers; opening speaker boundary and recognition errors remain. Outro music marker at 82:00, raw ends 84:11. Full coverage and audio attribution unverified. Inspection only; no episode HTML changes. Not full Bible approval. Next targeted transcript repairs.


### EP58 targeted repairs — 30 November 2026
7 targeted replacements committed (70b8867d4db671ad9531ff9458fde45267bde88d) and exact readback verified. Corrected opening speaker boundary, names, Futures and Pasts phrase and selected closing punctuation. Essay, results and layout unchanged. EP1–58 targeted repair stage now reached; not full retrospective approval. Remaining uncertain wording, long paragraphs, full sense/coverage, audio attribution, strict essay fidelity and live visual QA outstanding.


### Second-pass transcript workflow — 30 November 2026
Use approximately 15-minute batches rather than attempting an entire long transcript in one tool output. Inspect original timestamped source alongside displayed turns; correct sentence sense, punctuation, obvious recognition errors, speaker boundaries and oversized paragraphs while preserving spoken wording. Verify each committed batch by exact repository readback, record timestamp coverage and unresolved audio-dependent uncertainties before proceeding. EP58 batches: 00–15, 15–30, 30–45, 45–60, 60–75, 75–end; assign crossing turns to their starting batch and document coverage. No full approval until all batches and outstanding checks are complete. Next batch EP58 00–15. No HTML edits in this checkpoint.


EP58 second pass batch 1 (00:00–15:00, including crossing turn at 14:51): 35 distinct replacement rules applied; commit 52c9ef8dbd65848a0e5efb3918d6631b65c38705, exact readback verified. Recognition and punctuation improvements only; original timestamped source/audio not independently checked in this pass, unresolved speaker boundaries and garbled phrases remain, so batch is provisional, not fully approved. Essay/results unchanged. Next: resolve batch 1 source and speaker checks before full signoff.


EP58 batch 1 source comparison completed through crossing turn ending 17:09 using transcripts/ep058.txt. 3/3 approved boundary reconstructions applied and verified (7233321a5dcfa1fa7a91e36e80a436730890e615). Speaker identities inferred, not audio verified. Remaining garbled phrases and audio QA outstanding. Next: batch 2, 17:09–30:00. Essay/results unchanged.


EP58 batch 2: source inspected 19:02–32:44 including crossing discussion. 23 wording rules and 2 speaker boundary changes committed (ab5d1e9e36a9281f0905ebc3491a099746252eeb), exact readback verified. Remaining garbled wording, paragraphing and audio attribution outstanding; any unmatched proposed boundary remains open. Essay/results unchanged. Provisional editorial repair only.


EP58 batch 3 (30:13–44:13): 34 matched wording corrections and reconstructed Tim/Ezra review boundaries, music marker, Alastair opening and voting turns. User explicitly requested best contextual speaker guesses. Commit c84c58cc11c93600a2154abe78fd4ed8e1d6df31; exact repository readback verified. Reconstruction remains provisional; uncertain wording and audio attribution not verified. Essay/results unchanged.


### Christmas special — 1 December 2026
Reading booklet archived in ChatGPT File Library: `FALLOUT_A_Spooky_Christmas_Selected_Readings(1).docx` (stable Library ID `libfile_80aca3e12df4819190240b03a917b725`). Nine original-text extracts: Arthur Machen, The Great God Pan; H. P. Lovecraft, The Festival; M. R. James, The Ash-tree. Approximately 500 words each. Prospective participants: DB, Al, Brendan, Zaz, Emma, Hary, Steve, Mac7 (spelling as supplied). Do not assign readers yet. Final editorial review, music and running order remain open. The Library reference is a retrieval locator, not a public download URL.


## Homepage stylesheet consolidation — 3 December 2026

- Audited the live-source homepage implementation in `index.html` and its inherited `styles.css` rules before editing. The homepage had **14 separate inline style blocks** (approximately 21.2 KB), including multiple successive manifesto layout/typography overrides, redundant Patreon rules, and orphaned CASH/sticker styling whose corresponding sticker markup is absent.
- Created `homepage.css` as the single homepage-specific stylesheet and linked it after `styles.css`. Moved the active contrast repair, hero/manifesto layout, descending manifesto type scale and alternating colours, responsive adjustments, top-right Patreon callout and secret-results-door styling into that file. Removed obsolete unused sticker/CASH styling and superseded manifesto rules.
- Preserved homepage copy, image references, archive markup, series filters, search, random-episode behaviour, Patreon destination, secret results link and Fall Blog door. No episode pages or shared episode CSS were changed.
- Commits: `homepage.css` ee34738744c70a8525f8072233f753329eea99be; `index.html` 97acbc441b8f933baf4846d1b08d1523c76eb3e9.
- Repository readback verification: linked stylesheet present; zero inline style blocks remain in the document head; key homepage copy and interactive destinations remain; consolidated CSS includes responsive manifesto rules and secret door. Original inline CSS 21,195 characters; new stylesheet approximately 6,493 characters.
- **Status: source consolidation verified; visual QA NOT YET VERIFIED.** The public GitHub Pages URL could not be rendered by the available browser retrieval, so no claim is made about desktop/mobile appearance or deployed cache. Next: obtain a real browser screenshot/visual check at desktop and mobile sizes, then make any evidence-based corrections. After that, audit homepage interactions (series filters, search, random episode, Patreon and Fall Blog door).


### EP58 second-pass batch 4 — 3 December 2026
Source-comparison and editorial repair completed for 44:13–60:50, including the crossing conversational sequence that begins at 59:02 and runs through the 60:50 handoff. Published page: `episodes/podbean-84835e2366f8b7.html`; original: `transcripts/ep058.txt`. Reworked 45 timestamped turns/segments. Corrected clear recognition and punctuation issues (including Seminal Live, Nommos, TASS, Krautrock, The Annotated Fall, Shaun Ryder, and Hey! Student), improved paragraphing and sentence continuity, and reconstructed contextual speaker changes. Particularly important: split Phil/Brendan interruptions and Ezra reading at 56:20–57:22; separated the multi-speaker exchange from 59:02 through 60:50. One passage in Ezra's poetic description and one crowd reference remain marked [unclear] rather than invented. Commit `381804abcaadabeaefe2de66a8a02966041e9273`; exact repository readback SHA `ed582d355b0742617d8a14a9b05bfd639283f7b2`. Structural verification: 45 timestamps present; paragraph and turn divs balanced; previous 61:02 Ezra block preserved. This is a contextual editorial reconstruction from the timestamped ASR text, not audio-verified. Full episode sense/coverage, audio attribution and final approval remain outstanding. Next: EP58 batch 5, 60:50–75:00, with crossing turn assignment by start time. Essay and results unchanged.


### EP58 second-pass batch 5 — 3 December 2026
Source-comparison and editorial repair completed for 60:50–75:09, including the crossing song excerpt beginning at 74:53. Published page: `episodes/podbean-84835e2366f8b7.html`; original timestamped source: `transcripts/ep058.txt`. Reworked 37 timestamped turns/segments. Reconstructed the Ezra and Tim written-comment readings, separated Phil's and Alastair's spoken contributions from Brendan's prompts, repaired the Hurricane Edward voting exchange, and separated the Phil/Brendan/Ezra contributions around 71:09–73:22. Corrected recognisable references including King Krule, Yojimbo, Royal Trux, US Maple, Tami Lynn, The Sad Skinhead, Camberwick Green and Jools Holland. Eight uncertain fragments remain explicitly marked [unclear] rather than invented. Commit `b444fb01d6caf8370133b2799b796fa4a8ebb2f6`; exact repository readback SHA `8f35483fc984f2ba4c63967f2952ab00c8006766`. Structural verification: 37 timestamps; paragraph and turn divs balanced; music markers at 74:53 and 75:01; next 75:35 Brendan turn preserved. Contextual ASR reconstruction only, not audio-verified. Full EP58 sense/coverage, audio attribution and final approval remain outstanding. Next: batch 6, 75:09–end (84:11), assign crossing turns by start time. Essay and results unchanged.


### EP58 second-pass batch 6 — 3 December 2026
Source-comparison and editorial repair completed for 75:01–82:00, covering the closing discussion of `Early Days of Channel Führer`, the final voting and episode sign-off. Published page: `episodes/podbean-84835e2366f8b7.html`; original timestamped source: `transcripts/ep058.txt`. Rebuilt 12 transcript turns/segments, splitting Phil Rigby's extended review, Brendan's response, Alastair's comments, Ezra and Tim's written reviews, and the final vote/sign-off. Repaired clear ASR and punctuation issues, including the 3/4 time signature, Ben Pritchard, Will Oldham, Memento, the song title and final qualifiers. Three uncertain fragments remain marked [unclear]. Music excerpt boundaries at 75:01 and 82:00 retained. Commit `448145746c639701a1b22e049c737c17ace285ad`; exact repository readback SHA `ded9bf6daae4e0d21cd72ce9cbd957a99022186a`. Structural verification: 12 turns; balanced paragraph and turn divs; following 82:00 music marker preserved. Contextual ASR reconstruction only, not audio-verified. **All six EP58 transcript batches have now been through the targeted second pass.** Next: full-episode editorial sense/coverage audit, then audio-dependent speaker/word verification and results/essay cross-check. Do not label EP58 fully approved until those checks are complete. Outro music/transcribed audio from 82:00–84:11 remains represented by a music marker, not verbatim song lyrics.


### EP58 whole-episode screening — 3 December 2026
Screened all 162 timestamped turn headings and opening text, explicit uncertainty passages and results recap. Five occurrences corrected (Ride Away twice, Mollusc in Tyrol, Half Found Bormann, poring over). Commit 0aba196d6a03afb0c2fe7b263d6fda9aba32a18a; readback 2fe3920f998cbedc1ac6504a933bf9f5157d6b94. Four results agree with closing recap. Remaining audio targets include 00:00 introduction; 53:14–53:24 voting; 56:40 Ezra reading attribution; 57:37–59:09 garbled names and exchanges; 65:15–67:42; 71:09–71:14 mixed speakers; 73:47; 75:35–75:55 mixed speakers; 77:33–80:24 closing dialogue. 15 explicit uncertainty markers remain. This is a screening, not a full line-by-line or audio audit; essay fidelity still requires review. EP58 not approved. Next: targeted audio/source review and early transcript sentence repair, then essay check.


## Mandatory Paragraph Sense Gate — 3 December 2026
Applies to every episode, including retrospective repairs. Work in approximately five-minute chunks, respecting conversational boundaries. Read EVERY paragraph against the original timestamped source and surrounding conversation. Test (1) sentence meaning, (2) coherent paragraph meaning that can be paraphrased internally, (3) conversational continuity and speaker attribution, (4) correct names, song titles and cultural references, and (5) fidelity to spoken meaning, humour and dialect. Internally classify each paragraph PASS (meaningful and faithful), REPAIR (recoverable through context; edit and reread), or AUDIO (meaning cannot reliably be recovered from text; inspect original recording where possible). Never invent dialogue or silently omit speech. Use best contextual named speaker guesses under existing attribution rules. Preserve original source and timestamps. Record statuses/counts and precise unresolved timestamps in the audit register, not in published speaker labels. After repairs, reread the entire chunk as continuous prose independently of the machine transcript; any remaining gibberish fails the gate. Structural checks, correction counts and punctuation alone do not establish editorial quality. Do not mark a chunk or episode fully approved while unresolved AUDIO passages or failed sense checks remain. Verify committed changes by repository readback. EP58 resumes at 00:00 with this gate; retain essay, results and layout.


## Mandatory transcription speed ceiling — 4 December 2026
User requires transcription to take no more than five minutes per complete episode (not per five-minute excerpt). Reject slower engines/configurations for the routine pipeline. Benchmark actual wall-clock runtime on a full representative episode on the Mac before adoption; do not claim the target is achieved without measurement. Prefer free local Apple Silicon-accelerated inference; CPU Whisper Medium is not the default. Existing CLI installation succeeded, but Medium runtime is unacceptable to the user. No paid credits. Preserve the Paragraph Sense Gate and source fidelity; if speed and quality cannot both be met, report the blocker rather than silently relaxing either. Next: benchmark an accelerated engine before building permanent automation.


### EP58 accelerated benchmark — 4 December 2026
whisper.cpp 1.9.6, Apple M1 Metal verified, small.en-q5_1, four threads, beam/best-of 1: 5082.1 seconds audio, 387.06 seconds wall time (6:27.06), SRT/TXT saved. FAIL five-minute ceiling by 87.06 seconds. Decode 245.30s, encode 78.26s. Raw output has recognition errors; quality not approved. Next candidate: base.en with identical settings, benchmark full episode and compare against small output; do not adopt if quality fails. Preserve both outputs.


### EP58 Base English benchmark — 4 December 2026
Apple M1 Metal, ggml-base.en.bin, four threads, beam/best-of 1, full 5082.1s episode. Wall time 255.98s (4:15.98), PASS five-minute ceiling by 44.02s; 33.9% faster than Small benchmark. TXT/SRT save reported. Accuracy NOT approved: obvious proper-name errors and repeated music transcription; compare against Small before adopting. Next: test Small with VAD or other speed optimisation while preserving dialogue coverage; retain Base as speed-qualified candidate.


### EP58 benchmark — 4 December 2026
whisper.cpp Metal, Apple M1, small.en Q5_1, 4 threads, greedy, Silero VAD: 5082.1 seconds audio in 385.39 seconds wall time; TXT/SRT saved. Failed 300-second ceiling. Quality not approved; remaining recognition errors and VAD coverage require audit. Next candidate: base.en Q5_1 with same settings; compare speed and fidelity before adoption.


### EP58 comparative transcript screening — 4 December 2026
Inspected uploaded SRT outputs: Small 1291 cues, Base 1531, Small VAD 720, Base VAD 939, Medium opening 46. Both VAD outputs begin at 10.24s and omit 'Hello and' compared with non-VAD outputs. Base non-VAD is the provisional speed-qualified default (255.98s), subject to mandatory editorial Paragraph Sense Gate. Base VAD runtime unconfirmed. All engines show recognition errors; no transcript approved for publication. Retain alternate outputs as EP58 cross-check evidence. Next: automate Base non-VAD and resume 00:00–05:00 editorial audit. Audio verification remains necessary for unresolved wording.


### EP58 Paragraph Sense Gate opening — 4 December 2026
00:00–05:00 opening repaired using Base, Small, Small VAD, Base VAD and Medium opening evidence. Replaced 10 turns with 19 (including music); 12 provisionally readable, 7 AUDIO-marked turns (00:09, 00:42, 00:49, 01:05, 01:13, 01:30, 02:03). Speaker assignments contextual guesses, not audio-confirmed. Preserved apparent 'chomping at the bites' joke rather than normalising it. Music boundary estimated 02:40 from alternate ASR. Commit 5e9c7c61b380a18497b256e553c2a021ff5d9bb8 exact readback verified. Not fully approved; unresolved introductions and attribution require listening. Next: verify actual music end and resume following discussion around 05:00; existing following turn timestamp may be inaccurate. Essay/results untouched. Local fallout script installation not yet verified.

### EP58 05:00–10:00 sense review — 4 December 2026
Compared original ASR, Base and Small against published four turns. Corrected opening timestamp to 05:21, missing negative in Happy Mondays history, Talking Heads sentence, simpler wording and floating paragraph; one unclear producer reference remains at 06:49. Music excerpt continues through 10:00. Six paragraphs reviewed: five provisionally readable, one AUDIO; music marker retained. Commit 5574e750e184be9f99bc7c9a05648eaed84fc842 exact readback verified. Speaker attribution not audio-confirmed. Next 10:00 onward; batch multiple five-minute checks per commit to reduce overhead. Not fully approved.

### EP58 10–30 minute targeted repair — 4 December 2026
47 contextual text replacements across the 10:24–29:02 turns, commit 0111835414acdb2fa3ddfab7923da644d8a4d70c exact readback verified. Corrected album/name references and obvious malformed phrases; marked unrecoverable fragments. This was a targeted published-text screening, NOT a completed source-comparison Paragraph Sense Gate: alternate ASR and audio not rechecked in this pass, some replacements contextual guesses and omissions require source reconciliation. Essay/results unchanged. Next targeted batch 30–50; full source fidelity audit remains required for 10–30. No final approval.


## OUT/OFF — Blur extracurricular chronology checkpoint (4 December 2026)
- Working reference: https://docs.google.com/document/d/1be38jPXiVUsj3Kcv8lJrt9ze-C_QjeI0MQcvupDYDns/edit
- Keep January 2017–4 December 2026 as one continuous era, with year headings and A (Albarn), B (Blur), C (Coxon), D (Rowntree), J (James) codes.
- Credit-level audit added guest, production and session work; distinguish new performances from legacy composition credits and recording dates from release dates.
- Repaired malformed paragraphs and duplicate entries after connector index errors; read back the complete main chronology and confirmed all ten year headings and restored reunion entries. Source register retained. Good enough for podcast preparation, not an exhaustive sessionography. Legacy tabs and strict within-year ordering remain outside this verification.
- Next: only targeted evidence-led checks of missing credits or episode preparation; do not restart the chronology. Use native paragraph indexes, not exported-text offsets, for future edits.


### Christmas special — 5 December 2026 visual and format checkpoint
- Current title: **Entrances Uncovered**. Cover subtitle: **An Assemblage of Supernatural Tales & Musical Curiosities of a Sinister Disposition**. Do not restore “All” or “Makes Me Tremble”.
- Four original F.A.L.L.O.U.T. host caricature heads added to the cover in a Victorian engraving treatment: period hats, prominent moustaches, facial hair, high collars and cravats. The four portraits are arranged as a single horizontal group. Generated cover art uses the established four-host caricature concepts (headphones/beard; spiky-haired stern face; bespectacled bearded beret; bald/closely shaven bespectacled face), adapted to the Victorian style.
- Verified output: `FALLOUT_Entrances_Uncovered_Victorian_Cast.pdf`, 17 A4 pages. Page 1 replaced with the new full-page sepia/engraved Victorian cover; pages 2–17 carried forward unchanged from `FALLOUT_Entrances_Uncovered.pdf`. Cover visually inspected after export. This is a verified cover update, not a full interior re-audit.
- Canonical story material remains the nine extracts in Library document `FALLOUT_A_Spooky_Christmas_Selected_Readings(1).docx`: Arthur Machen, *The Great God Pan* (3); H. P. Lovecraft, *The Festival* (3); M. R. James, *The Ash-tree* (3). MES is the Italian guest, NOT Mark E. Smith.
- Host role: Brendan does not take a full reading. At the start of each story he reads approximately the first 50 words of that story as the opening, then says: “We are the F.A.L.L.O.U.T. Readers, and this is [story title], by [author].” These are story openings, not newly written plot introductions. The separate “Introductions & Hot Takes” segment belongs at the very top of the running order, not before each story.
- Provisional staggered running order: opening “Introductions & Hot Takes”; Act I *The Great God Pan* readers Al, Zaz, DB, then music selections (two songs each) from Steve, Mac7, MES; Act II *The Festival* readers Emma, Jess, Hary, then two songs each from Al, Zaz, DB; Act III *The Ash-tree* readers Steve, Mac7, MES, then two songs each from Emma, Jess, Hary. This deliberately schedules each trio’s songs before their reading contribution, avoiding any reader having to read and then immediately play their songs. Brendan hosts throughout.
- Outstanding: reconcile and inspect all interior pages against this canonical running order, ensure reader labels and three opening extracts are correctly placed, check all 18 song slots and the enlarged running-order typography, then update this checkpoint with the verified final manuscript link. Do not claim full manuscript/Bible completion until those checks pass.


### EP59 R1 — 8 December 2026
Page `episodes/podbean-03fad333722401.html` is legacy archive shell; source `transcripts/ep059.txt` exists (82,696 characters, 1,630 timestamped segments), despite page placeholder claiming no source. Opening confirms EP59; preserve raw source. Spoken sign-off around 76:15; repeated ASR phrase through 101:16 requires audio verification, not dialogue publication. Closing recap 75:39–75:50 supports winners Fortress / Deer Park, Gross Chapel – British Grenadiers, The $500 Bottle of Wine, Outro (Reformation), defeating Look Know, Black Monk Theme Pt. 1, Beatle Bones and Smokin' Stones, Pacifying Joint respectively. EP58 uses `assets/faloout early.png`; EP59 artwork identity not yet independently confirmed. Preserve original audio and Podbean links. Next R2 canonical layout; essay, readable transcript, results, artwork and visual QA outstanding. EP59 not Bible approved; no page edits in R1.


### EP59 R2 — 8 December 2026
Canonical shell committed `336af42c37449f386ae3241f4ae305474cdbb6c2`, exact readback verified. 850px intended column, split title, Patreon, original banner/audio/Podbean link, three navigation anchors, cream essay/transcript sections, four source-confirmed results after transcript, back-to-top and footer. Shared styles and navigation linked; single scoped page style, no global changes. Original notes preserved, obsolete no-source claim replaced with raw transcript link. Artwork omitted pending confirmation, essay and readable transcript explicitly pending. Section order and four results verified in repository; live rendering/mobile not verified. Next R3 transcript reconstruction. Not full Bible approval.


### EP59 R5 — essay research brief (8 December 2026)
Working title: The Enemy of Everybody. Thesis: opposition as creative method and its risk of becoming convention; Lewis/Smith comparison is critical interpretation, not proof of shared politics. Target 1,800 words: opening 200; BLAST typography 350; industrial England 300; musical construction 400; limits of opposition 350; conclusion 200. Integrate musical examples organically, not song-by-song sections. Research leads checked: Tate Vorticism art-term entry (https://www.tate.org.uk/art/art-terms/v/vorticism), National Galleries of Scotland (https://www.nationalgalleries.org/art-and-artists/glossary-terms/vorticism), Wyndham Lewis: A Critical Guide (https://www.jstor.org/stable/10.3366/j.ctt1g0b6sv), Ben Uri biography (https://www.buru.org.uk/contributor/wyndham-lewis). Episode source 01:55–13:00 anchors literary discussion; 69:20–74:37 anchors Pacifying Joint debate. Further source reading for other musical examples and exact quotations required before final essay. R3 transcript incomplete; R4 opening audit in TRANSCRIPT_AUDIT_REGISTER.md. R5 brief only, no page changes. Next R6 draft.


## EP059 — approved essay publication checkpoint (8 December 2026)
- User explicitly approved The Architecture of the Kitchen Sink by G. R. Osschapel, GLC 95/100 (editorial assessment).
- Full approved prose inserted into episodes/podbean-03fad333722401.html; 1924 words, 24 paragraphs, no song sections or host references. Word count within Bible range.
- Page commit 24e3798a9c273bbabf3c933938f92db1539bbf64; exact source readback passed.
- Original notes, audio, results and transcript placeholder retained. Live deployment, artwork and readable transcript still outstanding; no full release pass claimed.


## Production, Publishing & Promotion — approved 9 December 2026
Canonical 22-step development scope; approval of specification is not implementation acceptance. Preserve existing website standards and the Podcast Blurb Bible.

### Phase 1 — Production
1. Import raw recording from Documents.
2. Convert audio to required format.
3. Truncate unnecessary silences while retaining natural conversational flow.
4. Balance speakers and music.
5. Apply compression and limiting.
6. Add F.A.L.L.O.U.T. intro and outro.
7. Export complete MP3.
8. Verify audio quality and full duration.

### Phase 2 — Editorial and publishing
9. Transcribe episode.
10. Write episode title and blurb using established house style.
11. Create episode cover using the next Fall release in chronological sequence from the previous episode's cover, not necessarily the current episode subject. Verify sequence before generating artwork.
12. Assemble audio, blurb and artwork for user approval.
13. Publish to Podbean.
14. Publish to Patreon.
15. Verify publication and retrieve live episode links.

### Phase 3 — Promotion
16. Generate platform-specific promotional copy.
17. Post to relevant Facebook groups, respecting group rules.
18. Post to X.
19. Post to Bluesky (BS).
20. Post to Threads.
21. Include cover artwork and live episode link.
22. Verify successful posts and log failures.

Goal: user supplies recording, reviews finished package and approves; automate remaining work wherever permissions allow. Prefer local processing without additional subscription costs. Previous audio test had excessive silences and truncated output around 45 minutes; full-length processing, quality and automated publication/promotion remain unverified. No publication is authorized by approval of this specification alone.

## EP59 visual standard clarification — 9 December 2026
User-confirmed EP6 reference: three navigation boxes side by side in ONE horizontal row, followed by the original cover, then essay. This supersedes the earlier artwork-before-navigation order for early-cover pages. Use the original early series collage at assets/faloout%20early.png where appropriate (EP6, EP58, EP59); do not claim it is unique episode artwork. MASTER55 forces display:flex!important and wrapping, so a normal local grid declaration is insufficient and 100%-wide links stack. Use the existing page style block with a higher-specificity rule:
```css
body .page-body.wrap > nav.jump{width:100%;box-sizing:border-box;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important;margin:0 0 12px!important;align-items:stretch!important}
```
Keep each link border-box, min-width:0, responsive type and equal cell widths; suppress MASTER56 pseudo-art spacer. Do not modify global styles without regression testing. EP59 implementation verified by repository readback; live visual confirmation still pending. Apply this check before publishing subsequent episodes.


### EP60 ten-round battery R1 — 44:59–50:17 (9 December 2026)
Page commit `5135743cdfbc973f86b4f3b8c1fd9f8df03a1a49`; exact full-page readback passed. Compared 78 timestamped raw entries against original page before editing; reorganised four passages into 13 contextual turns, separated recording excerpt, corrected Goodison Park, Mouse on Mars, Von Südenfed, Tromatic Reflexxions and Boer War. Speaker labels inferred, not audio verified; uncertain ASR retained. Essay/layout unchanged; 43 raw passages remain. Next R2 at 50:19. No final approval.


### EP60 ten-round battery R2 — 50:19–55:17 (9 December 2026)
Page commit `97cfdf6fa1459b3f794beccdb10c4a133d8aef54`; exact full-page readback passed. Compared 65 raw timestamped entries with four original passages, reconstructed 13 contextual turns, separated recording excerpt and Tim's written comments, corrected MES and DBL references. Speaker assignments contextual, not audio verified; unclear ASR retained and full Paragraph Sense Gate not passed. Essay/layout/results unchanged. 39 raw passages remain. Next R3 at 55:20. No final approval.


### EP60 ten-round battery R3 — 55:20–60:02 (9 December 2026)
Page commit `adb183bb652e8dbad850d342a3e34dd9519cc573`; exact full-page readback passed. Compared 83 raw entries against four original passages; reconstructed 33 contextual turns, including Blue Jam discussion, Tim's written comments, vote and next recording introduction. Corrected Wrexham, Dr. Buck, Chicken Yiamas, Jan St. Werner, Mouse on Mars, Pander! Panda! Panzer! and obvious voting ASR. Nervous Norvus marked probable; other garbled wording retained. Speaker assignments not audio verified; full Paragraph Sense Gate not passed. Essay/layout/results unchanged. 35 raw passages remain. Next R4 at 60:06. No final approval.


### EP60 ten-round battery R4 — 60:06–65:40 (9 December 2026)
Page commit `9631cccfa2657c55d80f29022af17f0a3d32975e`; exact full-page readback passed. Compared source passages with timestamped raw text; edited 92 entries into 12 contextual turns, separating Back to Animals recording, Phil/Ezra/Alistair responses, Tim's comments and appraisal recording. Corrected clear names and ASR (MES, Back to Animals, St. Werner, cheerful Charlie). Remaining garbled phrases at 60:50–60:57, 63:43, 64:28–64:31 and 65:03–65:36 require audio review; speaker assignments contextual, not audio verified. Full Paragraph Sense Gate not passed. Essay/layout/results unchanged. 30 raw passages remain. Next R5 at 65:43.


### EP60 ten-round battery R5 — 65:43–70:52 (9 December 2026)
Page commit `36c65ca4f3e2cca3872f61cb2d3173464dad2047`; exact full-page readback passed. Compared 78 raw timestamped entries against the existing source passage; reconstructed 22 contextual turns across the appraisal discussion, Ezra's post-capitalist/post-colonialist observation, Alien/working-class comparison, voting and the That Sound Wiped excerpt. Corrected clear episode references including English Dreaming, That Sound Wiped and Jbak Lois Lane. Speaker labels remain contextual/probable, not audio verified; garbled ASR wording retained where uncertain. Full Paragraph Sense Gate not passed. Essay/layout/results unchanged. 26 raw passages remain. Next R6 at 70:55. No final approval.


### EP60 ten-round battery R6 — 70:55–74:55 (9 December 2026)
Page commit `d4e23696003da4824c13e5d8b260521bd9ebb5df`; exact full-page readback passed. Compared 68 timestamped raw entries against source passage; reconstructed 10 contextual turns, separating Phil, Tim's written comments, Alistair and Ezra's extended reading of That Sound Wiped. Corrected obvious track/artist spellings and likely references; uncertain 'Orbital and Sleaford Mods' recognition retained as a best-effort correction pending audio. Speaker attribution contextual/probable, not audio verified. Essay/layout/results unchanged. 22 raw passages remain. Next R7 at 75:00. No final approval.


### EP60 ten-round battery R7 — 75:00–77:14 (9 December 2026)
Page commit `8442e7854e8479ef8f534770dc8274c7b95ffc43`; exact full-page readback passed. Compared 30 raw timestamped entries with the monolithic source passage; separated Brendan's introduction to Jbak Lois Lane, the recording excerpt and Ezra's response into three contextual turns. Corrected title to Jbak Lois Lane and obvious Mark E. Smith transcription. Ezra attribution is probable, not audio verified; excerpt wording remains raw where unclear. Essay/layout/results unchanged. 21 raw passages remain. Next R8 at 77:20. No final approval.


### EP60 ten-round battery R8 — 77:20–80:47 (9 December 2026)
Page commit `3c549b0542a36078394bcb302be15dec95729bbf`; exact full-page readback passed. Compared 38 raw timestamped entries with source passages; reconstructed 13 contextual turns across the Jbak Lois Lane studio-sk it discussion, Alistair's response, the listening/whispering comparison, voting and That Sound Wiped preference. Corrected Mouse on Mars, hip-hop and Jbak Lois Lane spellings. Several speaker identities remain unverified and marked probable/unknown; heavily garbled phrases retained rather than invented. Essay/layout/results unchanged. 18 raw passages remain. Next R9 at 80:53. No final approval.


### EP60 ten-round battery R9 — 80:53–85:19 (9 December 2026)
Page commit `4d908109fb8962a702c1680d2c803f927e5caada`; exact full-page readback passed. Compared 68 raw timestamped entries with three source passages; reconstructed nine contextual turns covering the That Sound Wiped vote, final-showdown introduction, Long Fin Killie’s Heads of Dead Surfers recording excerpt, Brendan's review, Alistair's response and Pip's opening comments. Corrected likely names/titles (Mouse on Mars, MES, Long Fin Killie, Mild Man Jan, Heads of Dead Surfers), plus clear ASR (palate cleanser, Mother of God). Recording lyric transcription remains uncertain and is retained conservatively; speaker labels probable where not explicit and not audio verified. Essay/layout/results unchanged. 15 raw passages remain. Next R10 at 85:21. No final approval.


### EP60 ten-round battery R10 — 85:21–102:59 (9 December 2026)
Page commit `8f57e3c17b551bf15ef00ee546dff9c42e827754`; exact full-page readback passed. Compared all 372 timestamped source entries from 85:21 through 102:58 against the existing page passages; reconstructed 13 contextual transcript turns, separating Long Fin Killie review and Tim's notes, Fistful of Credits excerpt/review/vote, Heads of Dead Surfers result, I Want You feature and Top of the Pops clip, final discussion and signoff. Corrected clear names/titles (Mild Man Jan, Long Fin Killie, Inspiral Carpets, Mark E. Smith, Chicken Yiamas) and obvious recognition errors. Unclear dialogue/lyric transcription retained conservatively; speaker attributions remain probable/contextual where not independently verified. All 102:59 spoken material now contextually segmented; 37 repeated post-signoff Whisper tail entries remain explicitly flagged in the page note and raw transcript, not treated as dialogue. No raw unedited passage blocks remain in the episode page. Essay unchanged; layout and results unchanged. Full audio-based speaker verification and final Paragraph Sense Gate remain outstanding; this battery is complete as an editorial/source-coverage pass, not final transcript acceptance.


### EP62 R1 — 9 December 2026
User accepts EP61 and authorizes EP62 R1. EP62 A Cast Gone Maude, page episodes/podbean-0573e2045c8e2a.html, legacy archive shell. Raw source transcripts/ep062.txt (61275 characters, 1125 timestamped entries, last timestamp 62:11) exists despite obsolete page placeholder. Closing recap 61:07–61:14 supports Spectre vs Rector, The Littlest Rebel, Cab Driver and Cowboy George as winners. Opening includes cold-open sketch, guest Froze and Spinal Tap feature. Preserve raw source, original notes, audio and Podbean link. Next R2 canonical layout with horizontal navigation boxes and verified cover; essay and readable transcript outstanding. Audio duration and speaker identities not independently verified. No episode-page edits in R1; EP62 not approved.


### EP61 status correction — 9 December 2026
Repository readback confirms EP61 episodes/podbean-e61e6c460ffd7f.html remains a legacy shell without essay or readable transcript. Previous EP62 R1 statement of EP61 acceptance is withdrawn; user questioned completion and repository evidence confirms incomplete. Pause EP62 after source audit; resume EP61 R1. No episode page changes.


### EP61 R1 — 9 December 2026
Source audit: episodes/podbean-e61e6c460ffd7f.html legacy archive shell; transcripts/ep061.txt exists, 92,427 characters, 1,083 timestamped entries, last timestamp 91:57. Opening confirms EP61 and Steve from Church of the Fall. Closing recap 90:30–90:42 confirms Kicker Conspiracy over Barmy, Bad News Girl over Rose, The Acute over W.B., Fibre Book Troll over The Usher. Signoff 91:32; isolated 91:57 greeting flagged for audio review. Essay leads from 84:24–87:26 include lists, narrative, Alain Robbe-Grillet and Robert Aickman; verify exact references before drafting. Preserve original audio, notes, source and Podbean link. R2 canonical layout with horizontal navigation and verified cover. No page edits in R1; audio and speaker verification outstanding. EP62 remains parked.


### EP61 R2 — 9 December 2026
Canonical shell installed from EP60 reference, commit 730303366252b37881186ca03eda0b3756ed612c; exact repository readback passed. 850px column, split title, Patreon, original audio and Podbean URL, three horizontal navigation boxes with high-specificity grid rule, shared early cover asset verified present, cream essay/transcript panels, four confirmed results, footer and back-to-top. Original notes preserved in details; raw transcript linked. Shared early cover chosen by precedent, not independently confirmed as unique EP61 art. Essay and readable transcript pending; live rendering and audio not verified. Next R3 transcript reconstruction.


### EP61 R3 — 9 December 2026
Page commit e2588ebbe93ff379b271bdc44a6f1c740ef99e22; exact full-page repository readback passed. Reconstructed 1082 timestamped source entries into 118 provisional reading blocks, preserving source wording and order. Isolated 91:57 post-signoff greeting retained in raw source and flagged on page. Raw transcript unchanged. Essay, layout, artwork and results unchanged. Blocks are not verified speaker turns; recognition errors, contextual paragraph sense, audio and live rendering remain outstanding. Next R4 contextual transcript copyedit and speaker attribution, starting at 00:00. No final Bible approval.


### EP61 R4 — 9 December 2026
Commit 24f34519bd8ceabc3a550ad8d46cd5f88ec74ae8. Contextual opening copyedit 00:00–10:31 boundary: 24 recognition correction patterns and 15 contextual speaker breaks, with host role used where name not established. Unclear machine wording retained pending audio; speaker labels contextual, not audio verified. Later transcript, essay, layout and results unchanged. Exact page readback passed. Next R5 resumes at 10:31. Not final transcript acceptance.


### EP61 R5 — 9 December 2026
Commit a20fb85fdae380bedfc0a48818c0353b10566f6c. Contextual copyedit 10:31–20:56 boundary: 23 correction patterns, 11 paragraph/speaker breaks. Contextual labels only; uncertain wording retained, audio verification pending. Essay, results, layout and later transcript unchanged. Exact page readback passed. Next R6 starts 20:56.


### EP61 R6 — 9 December 2026
Commit 88914f8710f2b6968f223897c30ef5aa9fcaf782. Contextual copyedit 20:56–31:09 boundary: 27 correction patterns, 15 paragraph/speaker breaks. Barmy discussion and first vote; Kicker Conspiracy advances. Uncertain Monkees song title retained rather than guessed. Contextual labels not audio verified. Essay, layout, results and later transcript unchanged. Exact readback passed. Next R7 starts 31:09.


### EP61 R7 — 9 December 2026
Commit 83c6135358f7680bc0e66c108923ef094841fdb3. Contextual copyedit 31:09–45:30 boundary: 38 correction patterns and 17 speaker/paragraph breaks. Rose and Bad News Girl discussion; contextual attribution only, uncertain machine wording retained. Essay, results, layout and later transcript unchanged. Exact page readback passed. Next R8 starts 45:30. Audio verification pending.


### EP61 R8 — 9 December 2026
Commit da473dcfa8354d0d4f380fa990ac9e572e991512. Contextual copyedit 45:30–61:40 boundary: 37 correction patterns and 24 paragraph/speaker breaks. Bad News Girl vote, W.B. and opening The Acute discussion. Contextual attribution and unresolved recognition errors require audio review; essay, layout, results and later transcript unchanged. Exact page readback passed. Next R9 starts 61:40.


### EP61 R9 — 9 December 2026
Commit d5f98401c35de5b9c82e916eb1eb15fe6c957345. Contextual copyedit 61:40–91:32 signoff: 55 correction patterns and 28 paragraph/speaker breaks. First contextual pass now spans full spoken source; uncertain references and machine wording remain, speaker labels not audio verified. Essay, results and layout unchanged. Exact page readback passed. Next R10 essay construction and acceptance audit; further transcript polishing and live rendering still required.


### EP61 R10 — 9 December 2026
Commit 9273200394206ec37a9eb69d81d9fdb2437f5d99. Installed 1722-word thematic critical essay, 17 paragraphs, three thematic headings, no host names, source-grounded musical and literary detail. Exact page readback passed; transcript, artwork, navigation and four results unchanged. GLC self-audit: thematic integration and specificity pass; final 95/100 acceptance withheld pending independent editorial polish, byline confirmation, audio review and live rendering. Existing R2 navigation-before-artwork order retained as approved checkpoint but differs from canonical spec; requires user review. First battery complete, not final Bible acceptance.


### EP61 battery 2 R1 — 9 December 2026
User inspection: essay and formatting close; transcript needs work. Essay title must not repeat episode title. Renamed essay The Art of Productive Damage, preserved body and layout. Opening 00:00–09:40 second pass: 23 correction patterns, 14 reading breaks, unclear wording flagged. Original raw source retained; attribution/audio review pending. Commit 87c4fff3f791f429c314ab60c9898567290ad41f; exact readback passed. Next R2 starts 09:40.


### EP61 battery 2 R2 — 9 December 2026
Second contextual pass 09:40–19:59 boundary: 29 correction patterns, 15 paragraph/turn breaks. Football discussion, prescience and opening Barmy exchange. Ambiguities flagged, raw source preserved; audio attribution not verified. Essay/layout/results unchanged. Commit 623d0dcfb5a6a2dd363f22568c1f1b5fe18aeffc; exact readback passed. Next R3 19:59.


### EP61 battery 2 R3 — 9 December 2026
Second contextual pass 19:59–31:09 boundary: 31 correction patterns, 20 paragraph/turn breaks. Barmy discussion, songwriting and vote, Rose transition. Uncertain Monkees title and other garbled references explicitly flagged; raw source preserved. Audio attribution not verified. Essay/layout/results unchanged. Commit 59fa85aeea20948ddcc4fed34a47a8415a687061; exact readback passed. Next R4 31:09.


### EP61 battery 2 R4 — 9 December 2026
Second contextual pass 31:09–45:30 boundary: 62 correction patterns and additional reading/turn breaks. Rose, Marcia's keyboards, Bad News Girl introduction and soundtrack discussion. Uncertain wording explicitly flagged; raw source preserved. Speaker attribution contextual, not audio verified. Essay/layout/results and later transcript unchanged by scoped replacement. Page commit 482120d34089882d317078d788efcb315c9640a1; exact full-page readback passed. Next R5 starts 45:30. Final audio and live rendering checks outstanding.


### EP61 battery 2 R5 — 9 December 2026
Second contextual pass 45:30–55:21 boundary: 57 correction patterns and 23 additional paragraph/turn breaks. Bad News Girl, Michael Clark exhibition, Sonic Youth comparison, vote and W.B. opening discussion. Unclear recognition flagged; raw source unchanged. Speaker attribution contextual, not audio verified. Essay/layout/results and later transcript unchanged by scoped replacement. Page commit ee139cf98ec03e9a22cb9bec03fc48cbbc16d710; exact full-page readback passed. Next R6 starts 55:21. Audio and live rendering checks outstanding.


### EP61 battery 2 R6 — 9 December 2026
Second contextual pass 55:21–61:40 boundary: 42 correction patterns and 18 additional paragraph/turn breaks. William Blake, W.B. vocal hook, The Acute and Mark E. Smith solo recordings. Repeated question consolidated with explicit source note; uncertain recitations and speaker changes flagged. Raw source retained; essay/layout/results and later transcript unchanged. Page commit 557834b26398a90b94670e0dc8d01cc63c0b640f; exact readback passed. Next R7 starts 61:40. Audio attribution and live rendering outstanding.


### EP61 battery 2 R7 — 9 December 2026
Second contextual pass 61:40–68:46 boundary: 55 correction patterns and 25 additional paragraph/turn breaks. The Acute lyrics discussion, minor seventh/ninth harmony debate, guitar comparison and vote. Uncertain titles, recognition and attribution flagged; panel banter distinguished from verified facts. Raw source retained; essay/layout/results and later transcript unchanged. Page commit 4177c12efc207e07c68710303c4f8c511be1f17f; exact readback passed. Next R8 starts 68:46. Audio attribution and live rendering outstanding.


### EP61 battery 2 R8 — 9 December 2026
Second contextual pass 68:46–79:32 boundary: 68 correction patterns and 33 additional paragraph/turn breaks. Fibre Book Troll, technology critique, late-era instrumentation, compilation versus album version and panel commentary. Uncertain recognition and speaker changes flagged; raw source retained. Essay/layout/results and later transcript unchanged. Page commit 0e821959143b57dd08833e9d24da69fce0556a35; exact readback passed. Next R9 starts 79:32. Audio attribution and live rendering outstanding.


### EP61 battery 2 R9 — 9 December 2026
Second contextual pass 79:32–91:32 sign-off: 96 correction patterns and 43 additional paragraph/turn breaks. Late-era discussion, Louder Than Words, The Usher, literary references, final vote and farewell. Uncertain recognition and attribution flagged; raw source retained, including 91:57 apparent restart outside sign-off. Essay/layout/results unchanged. Page commit cd382724e35d34f0fdfc52ce1639c1b603cd1dfd; exact readback passed. Second contextual pass now covers the full episode through sign-off. Next R10 acceptance audit; audio attribution and live rendering outstanding.


### EP61 battery 2 R10 — 9 December 2026
Acceptance audit of page at R9 commit cd382724e35d34f0fdfc52ce1639c1b603cd1dfd. {"essayWords":1722,"essayParagraphs":17,"theStarts":1,"headings":3,"byline":false,"turns":118,"ordered":true,"paragraphs":425,"maxParagraph":227,"over120":10,"unclear":140,"rawEntries":1083,"results":["Kicker Conspiracy","Bad News Girl","The Acute","Fibre Book Troll"],"recap":"[90:35] troll the acute bad news girl kicker conspiracy goes through that's right isn't it i think\n\n[90:42] steve that was a bit of a marathon thanks for for coming along i know you've had a busy\n\n","balanced":true}. Early-cover nav-before-artwork order retained under user-confirmed EP6 exception; high-specificity three-column grid and original cover/audio/source links present in HTML. Essay title and episode title present; essay retained, no invented byline; three thematic headings below general 4–8 target, references to discussion remain and final 95/100 GLC not established. All four winners agree with closing raw recap. Second contextual pass banked through sign-off, but uncertainty markers, audio-dependent attribution and complete semantic coverage remain unresolved. No browser rendering inspected. Repository structural audit passed; full Bible acceptance withheld. No page changes in R10. User preview recommended before EP62 resumes.


### EP61 final attribution battery R1/5 — 9 December 2026
User practical review: page acceptable apart from speaker attribution, particularly Brendan labelled Host. User requests best contextual guesses rather than generic labels when uncertain. Keep one explicit provisional attribution disclaimer; do not claim audio verification. Reviewed all 95 Host-labelled excerpts; renamed to Brendan based on recurring moderator role and user confirmation, retaining existing two Brendan labels. No generic Host labels remain. Essay, artwork, layout, results and spoken wording unchanged. Page commit cef518ced49abc4909d3dfe330ababbba1931118; exact readback passed. Next R2 regular contributors; R3 guest attribution; R4 remaining unidentified turns; R5 final acceptance. Audio verification remains outstanding.


### EP61 final attribution battery R2/5 — 9 December 2026
Reviewed unidentified passages against surrounding questions, musical commentary and voting sequences. 25 best-effort contextual labels assigned to Brendan, Ezra and Phillip (including reading Tim’s votes); 39 unidentified labels remain for guest and residual attribution rounds. No spoken wording or non-transcript content changed. Page commit a7109c47b1d566559ee860d0bd1a72b38dea773d; exact readback passed. Guesses are not audio-confirmed. Next R3 guest attribution.


### EP61 final attribution battery R3/5 — 9 December 2026
Guest attribution: 14 previously unidentified passages assigned provisionally to Steve using interview continuity, personal recollections, Manchester event attendance and Church of the Fall show references. Some brief exchanges are weaker contextual guesses. 25 unidentified labels remain. Dialogue and all non-transcript content unchanged. Page commit 2ba9d34caab3cea4912b142e8f93e42d82615b88; exact readback passed. No audio verification. Next R4 residual speaker attribution.


### EP61 final attribution battery R4/5 — 9 December 2026
User confirmed live roster: Brendan, Phil, Ezra, Al and Steve (sole guest). Tim/Stu may contribute written comments read aloud, not live speech. Assigned all 25 remaining unidentified labels by contextual best guess, plus generic panel label to Brendan; standardized Phil and Al labels and identified Tim readings as provisionally read by Phil. Some short exchanges and the former panel passage are low-confidence guesses, not audio-confirmed. No dialogue wording or non-transcript content changed. Page commit 45309dc0b257527dc1e79233e47cd1585b543629; exact readback passed. Next R5 audit and explicit provisional attribution notice verification.


### EP61 final attribution battery R5/5 — 9 December 2026
Final repository acceptance audit: {"labels":227,"rosterOnly":true,"generic":0,"paragraphs":425,"balanced":true,"timestamps":118,"chronological":true,"notice":true,"rawLink":true,"essayTitle":true}. All named labels conform to user-confirmed live roster, with Phil provisionally reading Tim's written contributions. No generic speaker labels remain. R1–R4 page readbacks verified; R5 makes no page edits. Practical attribution target met at repository level; ready for user preview and EP62 continuation. Audio-confirmed identities, semantic transcript completeness, live browser rendering and prior full GLC certification remain unverified; do not claim full Bible certification. Preserve approved essay, artwork, layout and results. Next EP62 R2 canonical layout after user approval.


### SEO campaign R1–R2 — 10 December 2026
R1: Search Console screenshots confirm 2 indexed pages, sitemap submission accepted but processing failed with 0 discovered; live URL test confirms sitemap accessible to Google. Repository sitemap contains 215 unique in-scope URLs. Recheck after 48 hours; root cause not established. R2: self-referencing canonical tags added to index.html, episode-1.html, episode-2.html and episodes/podbean-fa2d58cfa40cb1.html; exact repository readback passed for all four. Homepage canonical is project root. No other HTML changed. Pilot only; remaining pages and live deployment verification outstanding. Next R3 canonical rollout audit.


### SEO R3 — canonical rollout
GitHub Actions run 48417363202 completed successfully; guarded sitemap-wide script validates existing canonical tags, adds missing tags, checks exact byte readback and reruns after commit. Five independent repository spot checks at sitemap positions 25, 60, 100, 150, 214 (zero-based) passed. User screenshot shows Pages deployment #806 successful. 215 sitemap URLs covered by workflow; independent live HTML audit and Google indexing remain outstanding. R3 banked at repository/workflow level. Next R4 live canonical and crawl audit.


## Source scepticism — CEO instruction, 13 December 2026
Treat Mark E. Smith's recollections as potentially unreliable. Attribute his accounts explicitly (e.g. ‘if Smith is to be believed’), distinguish other participants' recollections from independently corroborated facts, and do not promote entertaining anecdotes into established history without evidence.


### EP63 transcript reconstruction — 13 December 2026
Page episodes/podbean-d18fd85a1996b2.html previously contained a placeholder. Installed 146 provisional reading blocks covering 1375 timestamped entries from transcripts/ep063.txt; limited clear name/title normalization. Commit d5fdd9f0413f259cdfdc2fa4b381f3a4d7b3126a; exact repository readback and unchanged preceding essay verified. Raw source retained. This is structural reconstruction, not a completed contextual copyedit or speaker attribution pass. Full Paragraph Sense Gate, independent editorial review, canonical EP6 formatting and live rendering remain outstanding. Next: contextual transcript correction and attribution before final acceptance.


### EP63 acceptance audit — 14 December 2026
Opening attribution commit 19be0a55449b22f0752ea34b064e3abfc3c3010a verified. Audit: 1375 raw entries, 146 reading blocks, only 8 blocks contain named speakers (20 labels); 138 remain unnamed, starting 04:43. Pem appears in opening contextual introduction; roster not independently audio verified. Audio element and raw link present. Essay unchanged. Canonical three-button navigation, original episode artwork and results section absent in inspected source. Paragraph Sense Gate, independent editorial review, GLC certification and live desktop/mobile rendering not established. FAIL full acceptance. Next contextual speaker and sense pass from 04:43; then canonical layout and results.


### EP63 quick layout repair — 14 December 2026
Commit deaba725343383db0deb679ff0ee2e2161d4527b exact readback verified; essay unchanged. Added three equal horizontal jump links, instant anchor scrolling, 850px column, full-width audio, larger section headings and results after transcript. Winners from raw closing recap 82:14–82:22: Protein Protection, Unutterable, Bournemouth Runner, Paint Work. Original episode artwork still missing; live rendering and transcript attribution/sense remain outstanding. No full acceptance.


### Transcript editorial clarification — CEO 14 December 2026
Use bold contextual best guesses for named speaker attribution, including low-confidence guesses; one general provisional disclaimer suffices. Read every sentence for actual English sense, repair recognition errors, preserve Northern English dialect, slang, deliberate absurdity, obscure references and non sequiturs. Do not invent substantive dialogue. Independently reread for conversational sense. EP63 04:43–10:23 pass: ten blocks revised, contextual names and recording markers, source retained; commit f2cede3ddffb04be50b0a85c221efa05780d82cd exact readback verified. Some unclear phrases condensed or omitted in reading version; must reconcile against raw source before final fidelity approval. Next 10:23. No audio or live verification.


### EP63 EP6 formatting parity — 14 December 2026
Commit 87e743715fc3a1fe26944af6431adf3a7f5a691a exact readback verified; essay and transcript unchanged. Added early cover asset matching EP6/EP62, nav-before-artwork exception, archive backlink, split title, player bar, natural artwork ratio, consistent panel padding and larger headings. Source-level formatting repair only; desktop/mobile visual verification outstanding. Transcript resumes 10:23; 128 blocks remain unnamed. EP64 parked pending EP63 acceptance.


### EP63 actual EP6 template migration
Commit f30dcc604b885b6667da3444af44fb1d9aa1bf98 exact readback verified. Replaced legacy archive shell with EP6 header, hero, shared episode-layout.css and episode-navigation.js, jump navigation, artwork, essay and transcript containers, results and footer. Preserved essay and all 146 transcript blocks; original notes moved into collapsible details after essay. Live visual verification blocked; transcript acceptance remains outstanding.

### EP63 public trailer · 14 December 2026
Homepage CSS 707740d and index 5cfe162.
https://boleary1599-wq.github.io/fallout-podcast/#trailer-63 — public homepage, between hero and archive. Verified clean link after reload. Browser playback advanced from 40:23 through the cut to 81:35 and stopped at 81:39. Full episode link opened EP63. Streamed Podbean excerpts, no exported file or social posts. No transcript acceptance implied.


### SEO R4 — live canonical audit — 17 December 2026
Master Index, universal protocol and relevant SEO checkpoint consulted. Read-only workflow `.github/workflows/seo-live-canonical-audit.yml`, commit c1dbab2dce67be264fce3a783b53cbfa3821db7a, run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49966916874, job 154015483544 SUCCESS. Live sitemap 215 unique URLs plus homepage tracking variant: 216/216 HTTP 200, no final URL changes, exactly one matching canonical each, zero failures. Independent second-pass log parsing reconciled all 215 repository sitemap URLs with live rows and confirmed tracking variant canonical to clean root. JSON artifact 17077310393 uploaded. Search Console screenshots: one affected tracking URL, last crawled Dec 9 before Dec 10 rollout; validation started Dec 17, Google verdict pending. Scoped R4 practical standard met; no website content changes. Audit checks raw HTML, not rendered DOM, Google-selected canonical, indexing, robots directives or unsitemapped URLs. Workflow uses four concurrent requests and retry; upload-artifact v4 runtime deprecation warning nonfatal. Next R5 indexed vs submitted coverage; monitor Google validation. No claim of Google indexing success.


### SEO R5 — indexing coverage checkpoint — 17 December 2026
CEO Search Console screenshots: report updated Dec 14 shows one indexed URL and one excluded tracking variant; sitemap submitted Dec 10 showed Couldn't fetch, unknown type, no last read, zero discovered. Resubmitted Dec 17; same status immediately afterward. Browser displayed XML; Google URL Inspection live test Dec 17 13:39 JST reports URL available to Google and page can be indexed. This proves live inspection accessibility, not sitemap ingestion or Googlebot scheduled crawl success. R4 live audit 215 URLs passed. No further resubmission or XML indexing request advised; recheck in 48–72 hours. R5 OPEN pending successful processing; HTTP headers and root robots checks outstanding. R6 sample: homepage title/description present; EP1, EP2, EP63 titles present but descriptions absent; full archive audit required.


### SEO R6 — metadata inventory — 17 December 2026
Workflow commit 90f8ed58eaf244f70c0e331d5c0066e3c5c1ffc1; run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49977703131 job 154051069993 SUCCESS; artifact 17080354364. Independent log reconciliation against repository sitemap: 215/215 HTTP 200 exact final URLs; 214 missing descriptions, zero missing/duplicate titles, zero duplicate descriptions among existing descriptions, zero missing H1, three multiple H1, zero detected noindex flags. Sitemap HTTP 200 application/xml; domain root robots.txt 404 (not inherently a crawl block). R5 Google ingestion still pending. R6 inventory complete; remediation acceptance NOT met. Proposed practical targets: all eligible pages have one nonempty unique accurate title and description, clear primary heading, no unintended indexing restrictions; multiple H1 reviewed contextually, not automatically a defect. Editor challenge: missing descriptions do not themselves prevent indexing; Google may generate snippets; semantic accuracy requires source review; raw HTML audit not rendered DOM. Next content-grounded metadata pilot, independent review, then batch rollout and rerun. No public content changed.


### SEO R6C — five-episode metadata pilot — 17 December 2026
EP1–4 and EP63 selected to cover early and recent archive. Actual essay paragraphs and matchup headings inspected; unique song-led titles and descriptions installed. Commits fbe359de404bb77190361d08dc0a8cd15e0e0b85, 95473db5525d67b6e10acd7c87bc9a70a3ccae6f, 40d75f7f4e073ab1bea38b392b04731c69ab3f4a, 701ec597a3f654b12f5c965368c7c9d6450ef1ab, e7d771ebf3d7f09f41db0f15855239e8526740e1. All five exact readbacks verified; reversing metadata substitution reproduced original HTML exactly. Editorial challenge: song-led titles omit some original episode names, intentionally prioritize discoverability; original visible titles retained. EP63 description frames recording anecdote as discussion rather than independently verified historical fact. Google may rewrite snippets; no ranking promise. Repository pilot passed scoped preservation and content-grounding checks; live deployment and full audit rerun outstanding, expected missing descriptions 209 only if no other changes. Do not scale until live verification.


### SEO R6C — live acceptance — 17 December 2026
Run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49978564525 SUCCESS, job 154053856403, artifact 17080873850. Inspected actual five pilot log rows: exact intended titles and descriptions present, HTTP 200, unchanged final URLs, no robots restrictions. Full 215-page audit: 209 missing descriptions (down from 214), zero missing/duplicate titles, zero duplicate descriptions, zero noindex flags, zero fetch errors, three multiple H1 unchanged. Scoped pilot live acceptance met; Google indexing/ranking not established. Proceed with content-grounded batches, preserving HTML outside metadata. R6 archive remediation remains open.


### SEO R6D batch 1 — EP5–24 — 17 December 2026
Metadata commit 94e8efe3250546bc9770cec10b1ca89624967af7; 20 unique song- or era-led titles and page-specific descriptions based on essay headings, opening paragraphs and matchup/result blocks. EP9 and EP18 identified as era reviews; no unverified vote winners asserted. GitHub compare shows exactly 20 modified HTML files, each 2 additions/1 deletion. Exact readback and reversible metadata-only comparison pass 20/20. Audit commit 8238b4ad16791078886b4488bea090df793e781a fixes malformed double-escaped noindex word-boundary regex and adds checkout-based repository-to-live metadata comparison with deployment wait. Run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49984274562 SUCCESS, job 154072501256, artifact 17084875078. Independently parsed 215 rows and confirmed 20/20 exact intended title/description, HTTP 200, no URL changes, no robots restrictions. Full audit: 189 missing descriptions (209 before), 0 missing/multiple/duplicate titles, 0 multiple/duplicate descriptions, 0 noindex, 0 fetch errors, 0 repository/live metadata mismatches; 3 multiple H1 unchanged. Scoped batch passes Bible standard. Editor challenge: original visible titles remain; SEO titles are intentionally search-led and may be truncated/rewritten by Google. R5 indexing unresolved. Next EP25–44, then remaining series/archive pages in source-grounded batches.


### SEO R6D batch 2 — EP25–44 — 17 December 2026
Commit 91f8701913757b53ed6a036ae5d62aacd0e6ba07. Twenty additional unique titles/descriptions, based on actual essays, matchups and original notes; era, Christmas, solo-bracket and second-chance specials identified accurately. All 20 exact repository readbacks and reversal tests pass. Live run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49984606132 SUCCESS, job 154073568177, artifact 17084313734: independently matched all 20 intended metadata pairs, HTTP 200 and no URL changes or robots restrictions. Full 215-page audit: 169 missing descriptions; 0 missing/multiple/duplicate titles, multiple/duplicate descriptions, noindex flags, errors or repository/live discrepancies; 3 multiple H1 unchanged. Scoped batch meets Bible standard. Next EP45–62 and EP64–65; EP63 already repaired. Google ingestion remains unresolved.


### SEO R6D batch 3 — EP45–62 and EP64–65 — 17 December 2026
Commit 282b190763cf03aec8e985799186864af88f3a7b. 20 unique content-grounded metadata pairs, with EP64–65 explicitly based on original notes/audio only (no essay or transcript asserted), EP63 already repaired. Exact readback and reversible HTML preservation tests pass 20/20. Live run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49984892453 SUCCESS, job 154074489138, artifact 17084646140. Independently checked 20/20 exact intended metadata; full audit 215/215 HTTP 200, 149 missing descriptions, no duplicates, multiple metadata tags, fetch errors, robots restrictions or repository/live discrepancies, 3 multiple H1 unchanged. Scoped batch passes. Next remaining 149 original-notes/audio shells; use notes and series-specific metadata; do not imply transcripts or essays exist.


### SEO R6D — archive-wide rollout COMPLETE and live verified — 17 December 2026
Final commit 89b93255f401cab12443d995abd33959b800c63c adds metadata-only changes to remaining 149 source-note/audio pages (EP66–187; Blur Bside the Bsides, NotFall, Monks Off, B.E.E.F.O.U.T., Shaggs and live Fall bonus). Titles and descriptions authored against actual original episode notes, with song/guest/album/series specificity; no claims of unavailable essays, transcripts or verified winners. Final group staged in 20-page chunks and atomically published as a homogeneous notes-only batch, rather than running 8 separate deployments. GitHub compare shows exactly 149 HTML files each two additions/one deletion, plus audit workflow probe change; 149/149 exact independent readbacks and reversal checks prove all nonmetadata HTML unchanged. The earlier 60 new pages also passed exact repository readback/reversal tests; total added in R6D 209. Sitemap unchanged; prior 5 R6C repairs and homepage retained. Final workflow run https://github.com/boleary1599-wq/fallout-podcast/actions/runs/49985704757 SUCCESS, job 154077147194, artifact 17084268336. Independently parsed all 215 live rows; reconciled URL set 215/215 with repository sitemap; 209/209 exact new intended metadata pairs, 215/215 HTTP 200 with matching final URLs, 215/215 exactly one nonempty title and description, 215 unique titles, 215 unique descriptions, zero noindex restrictions and zero source/live discrepancies. Missing descriptions reduced from 214 at original R6 inventory to 0. Three multiple-H1 pages remain (EP1, EP9, EP10): actual headings are respectively episode heading plus essay heading; not a missing heading, not changed within metadata scope. Consider semantic h2 cleanup separately after visual regression review. Editorial challenge: notes-only metadata is intentionally narrower than essay metadata; source notes sometimes have idiosyncratic spellings, and titles may be shortened or rewritten by Google. SEO metadata remediation meets scoped Bible standard; Google indexing/ingestion and ranking remain unverified (R5 open). Next: recheck Search Console sitemap processing, indexed coverage and canonical validation after 48–72 h; no redundant sitemap resubmission or ranking claims.


### Entrances Uncovered — Literary outreach checkpoint — 28 December 2026
The Christmas special published 25 December 2026 includes readings from Arthur Machen’s The Great God Pan, H. P. Lovecraft’s The Festival and M. R. James’s The Ash-tree. Official episode: https://falloutpodcast3557.podbean.com/e/entrances-uncovered-%E2%80%94-a-fallout-christmas-special/. CEO approved separate, personalised outreach emails with the listening link in place of an audio attachment and authorised relevant related organisations. Eight sends confirmed by Gmail SENT receipts: Friends of Arthur Machen (via chairman Ray Russell), H. P. Lovecraft Historical Society, Robert Lloyd Parry’s M. R. James Project/Nunkie, A Ghostly Company, Pleasing Terrors M. R. James Festival, H. P. Lovecraft Archive, Lovecraft Arts & Sciences Council/NecronomiCon Providence and Newport Festival of Words (Machen event connection). Each invited listeners’ feedback, connections and potential collaboration; no commitments made. Delivery, replies and acceptance remain unverified; follow up on responses rather than duplicating the outreach. No private email identifiers recorded in this public project file.


### 2027 F.A.L.L.O.U.T. provisional recording calendar — 28 December 2026
CEO-approved alternating Saturday plan from 16 January through 25 December 2027. Regular competition episodes every fortnight from 16 January (25 verified calendar occurrences). Off-week assignments: 23 January B.E.E.F.O.U.T. semi-final 1; 6 February semi-final 2; 20 February live F.A.L.L.O.U.T.; from 6 March the remaining 22 fortnightly off-weeks are OUT/OFF placeholders for live episodes, Arid Al and other specials, to be specified later. The earlier 23 January FALL EXCAVATE Pt1 hold was superseded by Beefheart semi-final 1; excavation remains an unscheduled candidate. Existing 16 and 30 January regular bookings preserved; two bounded recurring series and the early special holds verified against all 50 Saturdays with no duplicate or missing dates. Provisional only, not a publication schedule or confirmed guest bookings. No private calendar identifiers or access links in this public file.

28 December follow-up: CEO corrected the calendar's recording time; all 50 Saturday bookings now share the agreed evening slot and one-hour duration. Verified all dates and start/end times in the private calendar; episode order and bounded recurrences unchanged. Exact private calendar details are kept in the calendar.

28 December weekday schedule extension: CEO approved alternating Friday and Tuesday OUT/OFF recording placeholders through 2027. First Friday 15 January (Blur finale); first Tuesday 19 January (Charli XCX Odds & Sods 2 or finale, provisional). 26 Friday and 25 Tuesday occurrences verified, all in the agreed evening slot, alternating across weeks. Existing 4 January Berman special retained; earlier 8 January alternative hold repurposed for the 29 January Friday slot. No participant invitations sent; topics remain flexible. Saturday plan unchanged.


### EP63 R1 — opening continuity repair — 1 January 2027 JST
Page commit `35763a6452b8f511e337315039391de3f17f1761` covers 00:00 to the 11:38 handoff (including Rob’s crossing turn). Rebuilt 21 timestamp blocks into 31 contextual named/recording turns, reducing 45 duplicated/fragmented labels to 31. Joined the Spotify playlist, moving right along, spite his face, and other interrupted passages; grouped longer turns into paragraphs. The full 1,889-word existing displayed dialogue/recording-marker stream matches exactly after whitespace normalization and speaker/timestamp markup removal; entire page outside the scoped segment is byte-identical, exact repository readback and original raw source blob check passed, timestamps chronological. New turn timestamps are original source cue anchors, not measured speaker onsets. Contextual Rob attribution extended through 11:33 from unambiguous continuation; prior names retained. Second-pass challenge: existing machine errors and previously omitted raw words (e.g. 07:37) remain, some inferred names/turn boundaries require listening, and the latter unpunctuated portion requires R3 punctuation/sense work. No source-fidelity certification, independent human/editor review or deployed browser QA. 125 later unnamed blocks remain; next R1/R2 checkpoint 11:38. Essay, layout, audio, results and raw source untouched. IN PROGRESS, NOT BIBLE APPROVED.


### EP63 compact interview layout — 1 January 2027
User requested removal of individual speaker boxes and excessive scrolling. Page-local CSS override removes turn backgrounds, borders and padding, places existing timestamps and bold speaker names inline, and uses 17px Georgia with 1.55 line height and compact paragraph spacing. All timestamps retained for source navigation; all original HTML body content unchanged. Page commit `0c00369e09928c538ea9a8427ef2cd8aaa8fa660`; exact repository readback and preservation check passed. User visual confirmation pending; do not propagate globally until accepted. Transcript editorial checkpoint remains 11:38; audio and full sense gate outstanding.


### Speaker label consistency — 1 January 2027
User reaffirmed one global attribution disclaimer, best contextual speaker names, no repeated estimated/probable qualifiers. EP6 removed five repeated estimated qualifiers; commit `848682cb3e64fe5825cc715896ed47974adba62e`, exact readback verified. EP63 inspected: all 31 existing labels already free of qualifiers. Remaining unattributed passages and audio verification outstanding. No dialogue changed.
