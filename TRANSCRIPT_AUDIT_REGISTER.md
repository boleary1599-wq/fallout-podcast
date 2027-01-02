# Retrospective Transcript Intelligibility Audit Register

Started: 2026-11-29. Governing standard: [EPISODE_MASTER_SPEC.md](EPISODE_MASTER_SPEC.md), retrospective intelligibility audit introduced at commit `4d0fef9ec305d287a83691261e801c27a065b252`.

**Status meanings:** SCREENED = structural and opening-context inspection only; IN PROGRESS = manual comparison underway; BIBLE APPROVED = entire published transcript reviewed for sense and conversational continuity, source compared, all critical issues resolved, repository readback verified, and deployment/visual QA separately recorded. Contextual guesses must never be described as audio-verified.

**Batch 01:** Earliest published F.A.L.L.O.U.T. transcripts are Episodes 1–5. Beware: `transcripts/ep001.txt` is an OUT/OFF Blur B-sides transcript and **must not** be assumed to be F.A.L.L.O.U.T. Episode 1. The first three F.A.L.L.O.U.T. pages are root `episode-1.html` to `episode-3.html`; EP3 also has a separate Podbean page.

| EP | Published page | Intelligibility | Attribution | Paragraphing | Punctuation / vocabulary | Formatting | Corrections committed | Outstanding issues | Bible approval |
|---|---|---|---|---|---|---|---|---|---|
| 01 | [episode-1.html](episode-1.html) | FAIL: opening merges greeting/reply | FAIL: multiple voices in one named turn; 9 adjacent same-name boundaries (structural heuristic) | FAIL: 7 paragraphs >120 words, 3 >200; max 340 | Needs source/audio check; source link is `episode-1-transcript.txt` | 72 turns; review labels/timestamps | None in this retrospective audit | Locate authentic original; reassign opening exchanges; review all boundaries and paragraphs | NOT APPROVED — screened |
| 02 | [episode-2.html](episode-2.html) | FAIL: opening contains multiple speakers and unclear phrases | FAIL: 12 adjacent same-name boundaries | 1 paragraph >120 words; max 122; sense breaks remain | Recognition errors in opening need raw/audio verification | 53 turns; styling includes legacy border-left | None | Source mapping; all speaker handovers; intelligibility and CSS | NOT APPROVED — screened |
| 03 | [episode-3.html](episode-3.html) | INCOMPLETE: sentence sense not audited | FAIL: 388 adjacent same-name boundaries | 824 extremely small paragraphs, max 27 words; artificial fragmenting | Source needed | 419 blocks; old transcript markup | None | Reconstruct genuine turns, find reliable source, inspect separate Podbean page `episodes/podbean-f8ef4f2494c6b1.html` | NOT APPROVED — screened |
| 04 | [episodes/podbean-a1654b7a062867.html](episodes/podbean-a1654b7a062867.html) | FAIL: opening mixes voices, questionable wording | FAIL: 16 very broad turns; 5 adjacent same-name boundaries | FAIL: 13 paragraphs >120, 3 >200; max 290 | Needs source/audio check | Transcript source href points to absent `source-transcripts/` file | None | Recover raw source (the source-transcripts directory is absent), inspect all long turns and boundaries | NOT APPROVED — screened |
| 05 | [episodes/podbean-0db20e5a0eef7e.html](episodes/podbean-0db20e5a0eef7e.html) | FAIL: opening combines question and answer | FAIL: broad heuristic speaker assignments, no independent validation | FAIL: 45 paragraphs >120, 39 >200; max 371 | Multiple evident recognition errors | 51 long reading blocks; missing linked `source-transcripts/` file | None | Recover raw source and review full dialogue/audio; rebuild paragraphs | NOT APPROVED — screened |

## Source and evidence notes

- The GitHub main tree contains `transcripts/ep001.txt` through much of the archive, but `transcripts/ep001.txt` begins `Welcome to Bluh Podcast, B-side podcast episode one`; this is **not** a safe original-source mapping for F.A.L.L.O.U.T. EP01.
- The GitHub main tree has no `source-transcripts/` directory, although the EP03–05 published pages refer to it. Those links are presently unresolved in the repository.
- Counts above are deterministic HTML structural screening, not an audio-verified diarization check. Adjacent-label counts are provisional flags and not proof of actual speaker identity.
- The EP01 opening attributes the introductory greeting and response to Brendan in one paragraph. EP02 likewise contains question/answer and changing voices inside opening turns. Do not invent reconstructed dialogue to smooth them over.
- Published essays, results, art, audio/player and navigation are outside the scope of this audit and must remain untouched.
- EP58 is already known to have only partial repairs and remains NOT APPROVED.

## Next checkpoint

First recover the correct, authentic timestamped F.A.L.L.O.U.T. sources for EP01–05; then perform a complete turn-by-turn semantic and boundary pass. Cross-check unclear phrases against audio before correcting uncertain recognition errors. Save only defensible transcript-only corrections; verify changed files after commit and log the exact commit SHA per episode here. Do not upgrade any status to BIBLE APPROVED based only on counts, automation or selective sampling.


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


### EP11–15 targeted attribution batch

EP11: 6 edits, commit 699de004ff27f63b81d48e65ae56f925851502b8, exact readback true.
EP12: 4 edits, commit 3072c8c6932cb6c810c1154f85088488fe80f791, exact readback true.
EP13: 2 edits, commit 3d77cb37d1ad4900e9068d7f1f38e584b789aee7, exact readback true.
EP14: 4 edits, commit d6f524b1f75462c3e23b2754b3d9fac92afa11e0, exact readback true.
EP15: 3 edits, commit a1c39fdc2fa3c3106f092a1161ee6161613c56bc, exact readback true.
Contextual opening repairs only, including absent Ezra in EP12 and guest Martin in EP11. No audio or live rendering verification; full manual audit outstanding. EP13–14 legacy styling/timestamps remain outstanding. All NOT APPROVED. Next batch EP16–20.


### EP16–20 targeted attribution batch

EP16 6 edits (328b6ddb5dd7c664159b784b7eb1a309a95b0cf1); EP17 2 (f57b31a09e5b56a805d2767b7904b6b00ac8fc16); EP18 1 (8ab512ddb0a982e6db8ba0349cbb4fb1d8b9584d); EP19 10 (21d5612304390337b179b6a3cc7006404ca91685); EP20 6 (91eaddc1b042b9786c9dce85ac3573814b885402). Exact readback verified except EP19, where targeted label recheck returned true. Mixed voices within blocks remain; contextual labels only, not audio verified. EP18 spoken episode number discrepancy requires source check. All NOT APPROVED; live rendering and full audit outstanding. Next EP21–25.


### EP21–25 targeted opening repair — 29 November 2026

The previous selector failure was resolved. These episode pages do **not** use a common `id="transcript"` selector; each has an `id="epNN-transcript"` section containing `epNN-turn` blocks with episode-specific time and speaker classes.

- EP21: split Phil's introductory answer from the following Brendan introduction at existing [00:57] anchor. Contextual speaker separation; commit `699955427f8d7d63f7cbfb3175d0a084692c4a04`; exact GitHub readback verified.
- EP22: split Brendan's question from Phil's answer at existing 01:52 anchor. Contextual speaker separation; commit `700690128b0f5696356a7026df51abbd5250efd2`; exact readback verified.
- EP23: structurally inspected, 112 timestamped turns but **zero speaker names**. Mixed-speaker passages and recognition errors remain; no speculative attribution or modification committed.
- EP24: separated Brendan's greeting from Phil's answer at existing [01:10] anchor; commit `9086ebcc340708a6f61297af2dbed9ba4d6f1cbd`; exact readback verified.
- EP25: corrected the manifestly incorrect Al label on Brendan's self-introduction at existing [02:24] anchor; commit `7eb5f2a4777f02443641cdd4dcae9e0bc91871e2`; exact readback verified.

**Status:** Four targeted edits across four episodes, **not** a full retrospective pass and **no episode approved**. The added EP21 split marker is editorial context attached to an existing time, not an independently verified onset timestamp. Remaining throughout: source identification, complete sentence-by-sentence review, numerous mixed speaker passages, EP23 diarization, recognition errors, music boundary integrity, audio and live visual QA. The published pages contain no directly linked source-transcript TXT href in their transcript sections; do not assume the numbered files map to these F.A.L.L.O.U.T. episodes without verifying source identity. Preserve essays, artwork, results and navigation.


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


### EP58 second-pass batch 4 — 3 December 2026
44:13–60:50 completed against `transcripts/ep058.txt`, including the crossing dialogue from 59:02 through the 60:50 handoff. 45 timestamped transcript turns/segments reworked. Clear recognition/punctuation fixes, paragraph continuity and contextual speaker splits applied, especially the Phil/Brendan/Ezra exchange at 56:20–57:22 and the Alastair/Brendan dialogue from 59:02. Unrecoverable poetic wording/crowd reference retained as [unclear] rather than guessed. Commit 381804abcaadabeaefe2de66a8a02966041e9273; exact readback SHA ed582d355b0742617d8a14a9b05bfd639283f7b2; balanced HTML paragraph/turn tags verified; preceding 44:02 turn and following 61:02 Ezra turn preserved. Contextual ASR reconstruction only; no audio verification and no full EP58 approval. Next batch 5: 60:50–75:00 (assign crossing turns by their start time).


### EP58 second-pass batch 5 — 3 December 2026
60:50–75:09 repaired against `transcripts/ep058.txt`, including music excerpt from 74:53. 37 timestamped turns/segments reworked. Ezra/Tim written-comment readings separated, speaker turns reconstructed around the Hurricane Edward vote and Phil/Brendan/Ezra exchange, and recognisable references corrected (King Krule, Yojimbo, Royal Trux, US Maple, Tami Lynn, The Sad Skinhead, Camberwick Green, Jools Holland). Eight uncertain fragments retained as [unclear]. Commit b444fb01d6caf8370133b2799b796fa4a8ebb2f6; exact readback SHA 8f35483fc984f2ba4c63967f2952ab00c8006766. HTML paragraph/turn tags balanced; music markers and next 75:35 Brendan boundary verified. Contextual ASR reconstruction only; no audio verification and no full EP58 approval. Next batch 6: 75:09–84:11.


### EP58 second-pass batch 6 — 3 December 2026
75:01–82:00 repaired against `transcripts/ep058.txt`, covering final song discussion, written reviews, voting and sign-off. 12 turns/segments rebuilt with separate Phil, Brendan, Alastair, Ezra and Tim turns. Clear ASR/punctuation corrections applied; three uncertain fragments retained as [unclear]. Music excerpt boundaries 75:01 and 82:00 preserved. Commit 448145746c639701a1b22e049c737c17ace285ad; exact readback SHA ded9bf6daae4e0d21cd72ce9cbd957a99022186a. Paragraph and turn tags balanced; following 82:00 music marker preserved. Contextual ASR reconstruction only; no audio verification. All six targeted second-pass batches are now complete. Next: full-episode sense/coverage audit, audio-dependent verification and results/essay cross-check; EP58 is not yet fully approved. Outro 82:00–84:11 remains represented by a music marker, not lyrics.


### EP58 whole-episode screening — 3 December 2026
Screened all 162 timestamped turn headings and opening text, explicit uncertainty passages and results recap. Five occurrences corrected (Ride Away twice, Mollusc in Tyrol, Half Found Bormann, poring over). Commit 0aba196d6a03afb0c2fe7b263d6fda9aba32a18a; readback 2fe3920f998cbedc1ac6504a933bf9f5157d6b94. Four results agree with closing recap. Remaining audio targets include 00:00 introduction; 53:14–53:24 voting; 56:40 Ezra reading attribution; 57:37–59:09 garbled names and exchanges; 65:15–67:42; 71:09–71:14 mixed speakers; 73:47; 75:35–75:55 mixed speakers; 77:33–80:24 closing dialogue. 15 explicit uncertainty markers remain. This is a screening, not a full line-by-line or audio audit; essay fidelity still requires review. EP58 not approved. Next: targeted audio/source review and early transcript sentence repair, then essay check.


### EP58 Paragraph Sense Gate opening — 4 December 2026
00:00–05:00 opening repaired using Base, Small, Small VAD, Base VAD and Medium opening evidence. Replaced 10 turns with 19 (including music); 12 provisionally readable, 7 AUDIO-marked turns (00:09, 00:42, 00:49, 01:05, 01:13, 01:30, 02:03). Speaker assignments contextual guesses, not audio-confirmed. Preserved apparent 'chomping at the bites' joke rather than normalising it. Music boundary estimated 02:40 from alternate ASR. Commit 5e9c7c61b380a18497b256e553c2a021ff5d9bb8 exact readback verified. Not fully approved; unresolved introductions and attribution require listening. Next: verify actual music end and resume following discussion around 05:00; existing following turn timestamp may be inaccurate. Essay/results untouched. Local fallout script installation not yet verified.

### EP58 05:00–10:00 sense review — 4 December 2026
Compared original ASR, Base and Small against published four turns. Corrected opening timestamp to 05:21, missing negative in Happy Mondays history, Talking Heads sentence, simpler wording and floating paragraph; one unclear producer reference remains at 06:49. Music excerpt continues through 10:00. Six paragraphs reviewed: five provisionally readable, one AUDIO; music marker retained. Commit 5574e750e184be9f99bc7c9a05648eaed84fc842 exact readback verified. Speaker attribution not audio-confirmed. Next 10:00 onward; batch multiple five-minute checks per commit to reduce overhead. Not fully approved.

### EP58 10–30 minute targeted repair — 4 December 2026
47 contextual text replacements across the 10:24–29:02 turns, commit 0111835414acdb2fa3ddfab7923da644d8a4d70c exact readback verified. Corrected album/name references and obvious malformed phrases; marked unrecoverable fragments. This was a targeted published-text screening, NOT a completed source-comparison Paragraph Sense Gate: alternate ASR and audio not rechecked in this pass, some replacements contextual guesses and omissions require source reconciliation. Essay/results unchanged. Next targeted batch 30–50; full source fidelity audit remains required for 10–30. No final approval.


### EP59 — R4 opening sense gate (8 December 2026)
Source `transcripts/ep059.txt`, 00:00–05:12. Contextual audit only; no audio comparison or reconstructed page transcript yet. REPAIR: 00:33–00:49 matchup titles confirmed against original notes; 02:04–04:45 Wyndham Lewis, Vorticism, Mark E. Smith and BLAST identifiable from context. AUDIO: 00:18 opening formula; 00:57–01:49 nicknames, hair reference, introductory banter and speaker boundaries; 02:04–02:13 idiom; 02:33–02:40 birthplace/yacht wording; 02:50–03:06 accent and attraction wording; 04:07 interjection; 04:21–04:27 phrasing; 05:02–05:12 political qualification. PASS (provisional sense only): 03:22–03:44 party anecdote and comparison, 04:35–05:02 broad manifesto/industrialism discussion. Phil is contextually introduced at 01:55; Brendan probable opening host, other speakers unresolved. Do not treat this as source fidelity approval. Next: reconstruct opening turns with uncertainty markers, then continue through spoken sign-off at 76:15; repeated tail requires audio check. R3 remains incomplete.


### EP59 — R3 opening working edition (9 December 2026)
Committed 144 original timestamp chunks through 14:57 with 22 targeted recognition corrections to episodes/podbean-03fad333722401.html; commit 59dcef707399875f7987bd99c6ddfba309bca973, exact readback passed. This is an interim timestamped working edition, NOT a speaker-attributed or fully reconstructed transcript. Original source, approved essay and results preserved. Audio verification, paragraph grouping, speaker boundaries, remaining transcript and visual QA outstanding. Next: reconstruct contextual turns and continue 15:00 onward. Not Bible-approved.

### EP59 — R4 contextual grouping (9 December 2026)
Grouped 144 timestamp fragments into 22 contextual reading blocks, preserving all R3 passage text and start timestamps; original detailed timestamps remain in source TXT. Separate BLAST reading and archival Smith/Lewis excerpts. Mixed panel labels deliberately retained where identity is unresolved; not full named diarization or sentence-sense approval. Page commit b965fd659b58424d6fdcea49f06ee253a08a0645; exact readback passed. Essay/results unchanged. Next: split mixed voices, resolve recognition errors and long paragraphs, then continue 15:00 onward. Audio and visual QA outstanding.

### EP59 — R5 paragraph and recognition pass (9 December 2026)
Split 5 contextual blocks at sentence boundaries, applied 9 contextual recognition corrections. Maximum resulting paragraph 214 words. Page commit d3fc8042972716060938bf9a74bedbd5f2241852; exact readback passed. Original source and essay/results unchanged. Speaker labels remain provisional and mixed; audio and full sentence-sense verification outstanding. No Bible approval. Next: continue source coverage from 15:00.

### EP59 — R6 coverage extension (9 December 2026)
Added 396 source chunks from 15:06–29:59 in 19 contextual blocks, 21 targeted recognition corrections. Recording excerpts identified, raw uncertain wording retained; mixed labels and paragraph punctuation remain provisional. Page commit 9839c908fe27979b12270c6504b1ac7a1262c379; exact readback passed. Approved essay and original source preserved. Next 30:00–45:00. No audio/visual verification or Bible approval.

### EP59 — R7 coverage extension (9 December 2026)
Added 385 source chunks from 30:01–44:59 in 27 contextual blocks, 24 recognition corrections. First vote and Gross Chapel / Black Monk discussion included; recording excerpts distinguished. Mixed labels, uncertain phrases and punctuation remain provisional. Page commit 7a2cf155714dafd772c6d03f2225e2e0f3826d1b; exact readback passed. Approved essay and original source preserved. Next 45:00–60:00. No audio/visual verification or Bible approval.

### EP59 — R8 coverage extension (9 December 2026)
Processed 251 source chunks from 45:02–59:58 in 26 contextual blocks, 23 targeted corrections. Suspected ASR repetition at 46:34–47:30 and 59:41–59:58 condensed into explicit uncertainty notices, original TXT unchanged; audio review required before final approval. Second vote and $500 Bottle of Wine / Beatle Bones discussion included. Page commit cdca11cbd7768dd349f8596caec4c043c707cde1; exact readback passed. Essay unchanged. Next 60:00–spoken signoff, then audit tail. No Bible approval.

### EP59 — R9 signoff and tail audit (9 December 2026)
Processed 305 source chunks from 60:01–76:15 in 30 contextual blocks, 26 targeted corrections. All four matchup outcomes present. Post-signoff tail: 149 entries, all identical=true, 76:16–101:16; excluded from readable edition with explicit notice, original TXT intact. Audio confirmation still required. Page commit 8b0a4884806fb10b9a16855e809d3d89d8ea28fc; exact readback passed. Approved essay unchanged. R10: full structural, editorial and visual QA; no Bible approval yet.

### EP59 — R10 structural audit (9 December 2026)
Verified approved essay byte-for-byte against 24e3798a9c273bbabf3c933938f92db1539bbf64: true. Four results, player, source link, navigation anchors, header/footer present. Applied existing transcript-turn styling to 124 blocks, split 14 oversized paragraphs at sentence boundaries, disabled jump pseudo-element gap. Page commit 799b6ab155cde0806c7a8d08efaf2c57a282b3e3; exact readback true. FAIL full Bible acceptance: original artwork missing, live visual and audio verification outstanding, mixed speaker attribution and substantial ASR errors remain. Working edition only; do not mark complete.

### EP59 — polish battery R1 (9 December 2026)
Reduced essay bottom padding to 18px, removed last paragraph margin, set inter-panel gap to 16px and transcript top padding to 20px. Removed inherited 32px transcript-turn margins and strengthened navigation pseudo-element suppression. CSS-only change; body markup unchanged=true. Commit f454263f5637b6e8e580ac8d4ee16b406eab1248; exact readback true. Live visual confirmation outstanding; next R2 repeated speaker consolidation.

### EP59 — polish battery R2 (9 December 2026)
Consolidated 5 adjacent same-label blocks (124 → 119), retaining every dialogue paragraph exactly and first timestamp. Merges: 14:36 + 15:06 (Recording excerpt); 29:33 + 30:01 (Brendan — reading Tim's notes); 35:43 + 36:45 (Brendan); 42:47 + 43:37 (Brendan); 44:52 + 45:02 (Alastair). Mixed/Panel labels deliberately not merged because they may contain different speakers. Commit ae77ed3fd2816ab82413fc0eb833b866c08d0c1a; exact readback true; dialogue preserved=true. Next R3 attribution audit; audio verification outstanding.

### EP59 — polish battery R3 (9 December 2026)
Split 4 mixed-speaker blocks using explicit question/answer cues and source timestamps; all dialogue words preserved. Attribution contextual, not audio-confirmed; ambiguous exchanges remain collective. Commit f6d264d6e180bd9f291dd9b8740ba7e6c36cf4fe; exact readback true. Next R4 opening 00–15 editorial pass.

### EP59 — polish battery R4 (9 December 2026)
Opening 00–15 contextual editorial pass: 47 targeted wording, punctuation and capitalization changes; unclear readings flagged rather than invented. Archival excerpts, BLAST reading and recording excerpts left untouched pending audio/source checks. Essay unchanged. Some inferred readings remain provisional; opening still needs audio verification and further punctuation. Commit 328c427ed2d29e3c0494da783fc8ac84939b91fa; exact readback true. Next R5 15–30.

### EP59 — polish battery R5 (9 December 2026)
15–30 editorial pass: 7 manually punctuated blocks, 29 targeted replacements plus case normalization of remaining dialogue. Recording excerpts unchanged. Unclear passages flagged; inferred readings and remaining punctuation need audio/editorial confirmation. Essay unchanged. Commit e7966c20445ed732922cad3aca0eede8d49bed7a; exact readback true. Next R6 30–45.

### EP59 — polish battery R6 (9 December 2026)
30–45 editorial pass: 13 manually edited blocks, 21 targeted recognition replacements plus case normalization. Recording excerpts untouched; 44:52 merged turn includes early 45-minute material. Essay byte-identical. Inferred readings provisional; remaining long passages and audio require verification. Commit ea63dc1849ac33b4feb190c734dac0f0b495bb3d; exact readback true. Next R7 45–60.

### EP59 — polish battery R7 (9 December 2026)
45–60 editorial pass: 56 targeted contextual recognition, punctuation and title corrections. Recording excerpts and recognition-loop notices preserved; uncertain readings flagged. Essay byte-identical. Audio confirmation outstanding. Commit 1578f036aa115c875bf089575638d7a2a4e1ceae; exact readback true. Next R8 60–76.

### EP59 — polish battery R8 (9 December 2026)
60–76 editorial pass: 78 contextual recognition, punctuation and title corrections; uncertain speech flagged, recording excerpts untouched. Essay byte-identical. Full contextual editorial coverage now reached signoff, not audio-verified. Commit a2896bdf7f44afe02ee330c48912c5e84dc04e5e; exact readback true. Next R9 original artwork and layout.

### EP59 — polish battery R9 (9 December 2026)
Confirmed R1 spacing rules present. Explicit equal-width border-box essay/transcript panels, removed essay top margin and redundant final paragraph margins inside turns, added 6px speaker-label separation. Original Podbean listing inaccessible; repository index and approved historical page contain no confirmed episode artwork. No substitute inserted. Live visual and artwork checks outstanding. Commit 411036a9b801bafcf5c3ae872777461bb502375f; exact readback true. Next R10 acceptance audit.

### EP59 — polish battery R10 acceptance (9 December 2026)
Second ten-round battery finished. Navigation width and box sizing explicit, spacer selector aligned to master spec. Approved essay exact match to 24e3798a9c273bbabf3c933938f92db1539bbf64; 140 contextual transcript blocks, raw source SHA 52b9fc8662249bcb50ca1dc16ea4275a7e1f25e1, four result rows, source audio and Podbean link preserved. Six adjacent generic/mixed labels remain because individual identities uncertain. Original episode artwork missing, audio attribution and recognition verification outstanding, no live browser visual acceptance. Status: improved working edition, NOT full Bible acceptance. Page commit 10c8ee2a45793a42989de6c21d094c81d898bd04; exact readback true.

### EP59 — user visual reference correction (9 December 2026)
User supplied EP6 screenshot and requested horizontal boxes and cover artwork. EP6 and adjacent EP58 both reference assets/faloout%20early.png. Reused that original early series cover, not a claimed unique EP59 image. Navigation above artwork per explicit user visual reference, overriding prior master order for EP59. Existing equal-width three-column navigation retained; 12px gap. Commit 8f28c05d7b5b4d4aec5d2105dc09ec8fefc96de7; exact readback true. Live render and audio verification outstanding.

### EP59 — horizontal navigation regression fix
User confirmed cover visible but buttons stacked. Root cause MASTER55 shared display:flex!important and flex-wrap:wrap!important overriding local grid while links were 100% wide. Replaced existing local nav rules with higher-specificity important three-column grid and responsive link typography. No global changes. Commit 8d9cd14824bdec1b8858ff553622324e84485fe7; exact readback true. Live visual confirmation pending.

### EP59 speaker battery R3
Reviewed 16 uncertain main-discussion blocks; revised 12 labels, including four contextually inferred Brendan turns. Remaining mixed voices explicitly unidentified, not invented. Dialogue unchanged. R2 opening attribution remains outstanding. Audio verification unavailable. Commit 4a470c0267a022c12c8b172d6459b4a60f15343f; exact readback true.

### EP59 speaker battery R5 — acceptance audit
{"total":140,"panel":20,"unidentified":8,"contextual":8,"essayUnchanged":true,"navMarkup":"<nav class=\"jump\" aria-label=\"Episode navigation\">","navRule":"body .page-body.wrap > nav.jump{width:100%;box-sizing:border-box;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important;margin:0 0 12px!important;align-items:stretch!important}","cover":true}
R2 and R4 have no verified completion. Speaker attribution acceptance failed; do not mark episode fully approved. Audio and live visual confirmation outstanding. No page edits in this audit.

### EP59 — user acceptance, 9 December 2026
User reviewed latest page and said “close enough!” Accepted for publication by user despite documented speaker attribution limitations. Close active EP59 work; next episode EP60. This is user acceptance, not independent audio or browser verification. Preserve approved essay and layout.

### EP60 — battery R1 source audit (9 December 2026)
Target episodes/podbean-b91814d8caa9b9.html, 27 November 2022. Existing page falsely says no transcript supplied; canonical transcripts/ep060.txt recovered, SHA 9c2540af63d63dafc9d97d0b5b8b2f3b5401cd98, 94469 characters. Opening and ending inspected; spoken signoff 102:59 followed by repeated Thank you through 108:55, suspected ASR tail, not audio verified. Preserve original notes/audio/Podbean URL. Master spec inspected including EP59 horizontal navigation clarification. No page edits yet. Next R2 source mapping and results extraction, then essay and readable transcript; verify before publication.

### EP60 R2 — source mapping
Scanned timestamped source for competition transitions and closing summary. Zero-point tracks opening; ranked discussion through 47:08; playoffs 47:17–59:00, 59:09–69:05, 69:11–81:04, 81:24–93:13; automatic qualifier discussion follows; closing summary 102:25–102:35. Winners transcribed as Chicken Yamas, Back to Animals, That Sound Wiped, Heads of Dead Surfers and Inspiral Carpets I Want You (automatic). Exact title spellings and opposing tracks require verification; do not publish provisional spellings as facts. Essay direction: The Art of Being Somebody Else's Problem (provisional), Smith's disruptive presence in other artists' working methods. No page edits. R3 develop source-grounded essay.

### EP60 R6 — provisional editorial audit
R5 draft save failed because fetching a nonexistent draft path threw a 404 before creation. Draft remains in conversation, not repository. Provisional editorial assessment 86/100; strengthen musical specificity, reduce repeated integration/intrusion thesis, verify exact track titles and distinguish interpretation from source facts. No song=section. No page change or final essay approval. Recover complete draft before further publication work.

### EP60 R6 retry — revised essay recovered
Revised full essay saved at drafts/ep060-essay.md, 1805 whitespace-delimited words including headings; exact readback verified. Four thematic sections, no song=section. Added rhythmic analysis, theatrical mechanics, Hanley comparison and differentiated collaboration modes. Provisional GLC 91/100; track spelling and independent source/audio checks outstanding. Commit f0507a164fcd6e763c0e8bce20b4969581741510. Not published or user-approved.

### EP60 R7 — literary polish
Essay drafts/ep060-essay.md, 1910 words including headings, four thematic sections. Added source-grounded football/jousting passage (30:56–33:40), sharpened Oval/dub comparisons, tightened repeated formulations and italicised works. Exact readback true; commit 9b8be55782926413c1db5cfb92690b45afa9ab1f. Editorial GLC 94/100 provisional; exact release titles and audio not independently verified. User approval pending. No page changes.

### EP60 R8 — page construction and factual checks
Page commit bb0536071c7d88526414785017e586bd14a99edd; exact readback true. Draft corrected and verified true. Official Von Südenfed tracklist https://vonsudenfed.bandcamp.com/album/tromatic-reflexxions confirms Chicken Yiamas, That Sound Wiped, Jbak Lois Lane. Peel register https://peel.fandom.com/wiki/Mark_E._Smith supports Enigramatic Dream, Heads of Dead Surfers, Fistful of Credits. Second playoff loser segment title remains provisional. EP59 layout reused, original notes/audio/listing preserved, raw transcript linked, four results and automatic qualifier inserted. Readable transcript, live rendering, user essay approval and audio checks pending. Working page only, not final Bible acceptance.

### EP60 R9 — working transcript installation
1449 source entries through 102:59 grouped into 89 reading passages, all wording preserved apart from whitespace and HTML escaping. 37 post-signoff entries retained in raw source and disclosed. Passage boundaries are not speaker turns; no invented attribution. Page commit bb32be53d0cbf63c0ed1cbf0817922bcd184e928, exact readback true. Essay and results unchanged. Full contextual copyedit, speaker identification and live inspection outstanding; not Bible-standard transcript.

### EP60 R10 — acceptance audit
Repository page inspected against master spec. {"essayWords":1905,"sections":["Conditions of employment","The disobedient object","Administrative surrealism","The pleasures of insufficient control"],"sourceExact":true,"navThree":true,"navGrid":true,"spacerSuppressed":true,"order":[4874,5041,5241,19019,112006],"results":4,"oldEpisodeLeak":false,"rawLink":true,"speakerUnverified":89}. Structural and source-preservation checks pass; full acceptance withheld: 89 unattributed passages, contextual transcript copyedit, audio and browser rendering unverified, provisional loser title, essay user approval pending. Editorial GLC remains provisional 94/100. Next battery should prioritise transcript speaker-turn editing rather than repeat essay drafting. No page changes this round.

### EP60 battery 2 R1 — structural correction
User feedback: residual song=section and transcript insufficiently attributed. Removed four internal essay headings, added connective argument across former divisions; paragraph-level song clustering still requires further editing. Draft and page exact readback true. Page commit f35c18488c55d89bc351db0e027ab92e61f50a06. Transcript unchanged. Next round prioritise cross-recording synthesis and source-based speaker-turn copyedit; no invented attribution. No final acceptance.

### EP60 battery 2 R2 — cross-recording synthesis
7 cross-recording edits, 2000 whitespace words including headings; compared Gill/Von Südenfed rhythmic foundations, saxophone/drill, drill/typewriter, silence/posthumous voice, Norvus/poultry production. Tightened prose. Draft and page readback true; page commit adefc228a56d8156fddca7fdf9ff168439adb96a. Residual single-recording paragraphs require GLC review. Transcript unchanged. No final acceptance.

### EP60 battery 2 R3 — GLC and S=S refinement
5 targeted edits, 1970 whitespace words. Continuous essay, no internal headings; strengthened comparative argument and removed mechanical transitions. Provisional editorial GLC 95/100 (24+19+19+13+10+10), source fidelity still limited by lack of audio verification. Some individual-recording paragraphs retained for specificity; user acceptance pending. Draft and page exact readback true; page commit 9728ef1b229abf6299fe4436324e3e5ff56f956f. Transcript unchanged. R4 begin 00–20 minute contextual transcript editing.

### EP60 battery 2 R4 — transcript 00:00–20:00
97 context-based passages, 32 correction applications; named speakers from explicit prompts, probable labels marked, unresolved contributors unidentified. Original raw retained. Later source entries preserved and regrouped at exact 20-minute boundary. No audio verification; unclear ASR wording remains. Page commit f1144d83a0ca151f1f3128dd8d156bb20be25699, exact readback true. Next 20:00–40:00.

### EP60 battery 2 R5 — transcript 20:00–40:00
66 contextually attributed passages, 37 correction applications. Explicit prompts used; uncertain boundaries and probable identities marked, no audio verification. R4 edited passages retained, remaining source regrouped at 40-minute boundary. Raw source unchanged. Page commit 28c9d897a40810e2939a77cb381014583fa068f6; exact readback true. Next 40:00–60:00.


### EP60 fresh five-round battery — R1 (9 December 2026)
Essay paragraph-opening variation committed `588f25bc4667c33ce108d20c301dd35302223631`. Eleven body paragraphs previously opened with “The”; zero now do. Replacement openings checked in page readback; episode cover asset, three-column navigation, source transcript and results retained. This is a targeted rhythm repair, not proof of 95/100 or audio-grounded full editorial acceptance. Next R2: more substantive GLC/source-continuity improvements.

### EP60 fresh battery R2 — essay argument/cadence (9 December 2026)
Five targeted comparisons/cadence replacements committed `749bb89899d314cead3695a51a3c9707a1437a58`; exact GitHub page readback verified. Tightened recorded-voice hierarchy, poultry production and silence/voice contrast without introducing song sections or host names. Layout untouched. GLC 95 remains a provisional earlier editorial target rather than independently revalidated score. Next R3 transcript 40:00 onward.

### EP60 fresh battery R3 — 40:04–42:39 (9 December 2026)
Commit `913c0297e02a4ce2997ccec777f13c0d16a048cb`: two 40–42:39 ASR source passages reorganised into nine contextual turns. Concatenated dialogue was checked exactly against the two original page passages before write; no dialogue text or ordering changed. GitHub readback confirms nine labels (eight after first marker), new passage structure and disappearance of old two source headers. Original 40-minute+ timestamps are RANGE labels, not per-turn measured positions; some voices marked probable/unidentified. Initial exact whole-file readback comparison returned false; targeted post-write readback passed for changed segment. No audio verification, no clean-ASR claim. Next R4 42:47 onward.

### EP60 fresh battery R4 — 42:47–44:53 (9 December 2026)
Two ASR passages split into five conversational reading turns at commit `21bdc7808da5fdca5b3c5670b902122d4de388cc`. Exact concatenated source text verified before mutation; post-commit page readback confirms all five source spans present and both old monolithic passage headers removed. Uncertain speaker IDs explicitly unidentified/probable; timestamps remain source windows, not precision diarization. No recognition wording corrected without audio evidence. Layout and earlier transcript remain intact. Next R5 improve continuity/paragraph presentation, run final structural audit; full transcript remains NOT APPROVED.

### EP60 fresh five-round battery R5 — status/structural acceptance (9 December 2026)
Updated transcript status line committed `50de33777cfe4a3404896da0f49ba1730c641451`: contextual edit now reaches 44:53, but 44:59 onward still needs source-conversational editing. Post-commit GitHub readback verifies: three-column nav CSS retained; original early cover referenced; essay < transcript < results order; four result rows retained; raw ep060.txt source link present; body paragraphs opening `The` = 0; 47 machine source passages remain unedited/unattributed. Essay revisions R1–R2 and transcript segmentation R3–R4 are banked as targeted improvements, not final literary/audio/browser approval. No audio comparison or browser screenshot has been performed; therefore no full Bible-standard acceptance or independent 95/100 claim. Next: continue segmentation from 44:59, audio-check speaker and ASR errors, then genuine rendered visual QA and editorial re-score.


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


## EP62 — 13 December 2026 checkpoint
CEO approved Draft 3, The Fall, Such Is the Case; inserted in episodes/podbean-0573e2045c8e2a.html, commit d6b945d308539f3a342c65731dc97a775558a9b0; exact HTML readback verified. GLC 95/100 provisional, source certification outstanding. Raw transcript linked; edited attribution, canonical layout, results and live browser verification pending. Workflow: raw transcript → essay → assessment/redraft and CEO approval → transcript edit/attribution → layout/check → verify/bank. Live web fetch inaccessible; deployment not certified.

### EP62 preliminary transcript cleanup — seven batches
All seven batch files `transcripts/ep062-edited-batch01.txt` through `ep062-edited-batch07.txt` retrieved and checked: 115, 261, 226, 241, 165, 97, 20 timestamp entries respectively; total 1125 of 1125 raw entries. Original source unchanged. Preliminary recognition corrections only; speaker attribution, paragraph sense gate, music artefact handling, uncertain claims and publication layout remain outstanding. No final acceptance claimed.


### EP62 — Editorial pass 2 checkpoint (2026-12-13)
All seven editorial batch files `transcripts/ep062-editorial-batch01.md` through `transcripts/ep062-editorial-batch07.md` saved with individual readback verification. Source coverage: 00:00–62:11; 1125 preliminary fragments across seven batches. Contextual speaker attribution, dialogue reconstruction and music markers applied. Not audio-certified; source comparisons and historical claims require final review. Batch 5 allegation withheld pending verification. Batch 7 results explicit. Next: consolidate, independently compare against source, resolve or mark uncertainty, construct canonical layout and verify deployed page. Live page fetch unavailable via web tool on this date.


### EP62 consolidation and structural editorial audit — 13 December 2026
Consolidated seven editorial batches into `transcripts/ep062-editorial.md`; {"exact":true,"turns":292,"ordered":true,"first":0,"last":3731,"unclear":66,"rawEntries":1125,"words":9141,"results":true}. Removed batch headers and unverified reference-check assertions, retained editorial hold and uncertainty. Structural audit only: semantic completeness not certified; previous batches include paraphrases and uncertain labels contrary to strict verbatim gate. Independent line-by-line source comparison and named attribution pass still required. No episode HTML changed.


### EP62 publication checkpoint — 13 December 2026
Episode HTML updated on repository with 292 reading blocks, approved essay unchanged, original audio and raw transcript link, four results and 850px layout. Exact HTML readback passed. Attribution normalization includes weak contextual guesses for residual unidentified turns; not audio-certified. Full independent semantic fidelity audit not completed; condensed exchanges remain. Original episode artwork not located; no substitute invented. Live browser QA pending. Practical preview published, not full Bible certification.


### EP62 EP6 reference formatting correction — 13 December 2026
Compared actual EP6 and EP61 HTML. Applied approved early-cover nav-before-art order, reused EP61 early artwork (episode-specific artwork not independently established), labelled player, split title, archive link, standard results heading and back-to-top/footer. Original notes preserved in collapsible transcript introduction. Essay unchanged, 292 transcript blocks retained, exact HTML readback verified. Live visual QA outstanding.


EP62 user preview: formatting acceptable except undersized heads. Enlarged four-head banner to full 850px responsive column width; exact page readback verified. No other page changes. Live visual confirmation pending.


### EP63 Draft 2 editorial checkpoint — 13 December 2026
Working title Gonking Against the Grain: A Fantastical Life in the Accidental Avant-Garde; byline Terry Stoate's Missing Backdrop. Provisional GLC FALL v1 replacement rubric editorial score 91/100 (23/25,19/20,18/20,12/15,9/10,10/10). Not certified: exact word count and external claim verification outstanding. Draft 3 should incorporate opening fan taxonomy, verify Hanley chocolate anecdote, strengthen late Fall counterargument and reduce repeated diction. Preserve opening joke and closing lines. Essay remains in working chat, not published or approved; transcript editing follows essay approval.


### EP63 Draft 3 provisional GLC assessment — 13 December 2026
Gonking Against the Grain: A Fantastical Life in the Accidental Avant-Garde, by Terry Stoate's Missing Backdrop. Provisional literary assessment 95/100 (24,19,19,13,10,10); not certified pending exact word count and independent external source verification. Draft 3 incorporates fan taxonomy, Hanley chocolate anecdote, Anderson perspective and late-lineup counterargument. Draft remains in chat; no publication or user approval yet.


### EP63 approved essay publication — 13 December 2026
CEO approved Draft 3. Complete 1,892-word prose banked at transcripts/ep063-approved-essay.md and inserted into episodes/podbean-d18fd85a1996b2.html; exact readback passed for both. Original audio and notes preserved, false missing-transcript notice replaced with raw transcript link and editorial preparation notice. GLC 95 provisional; external historical source verification and live deployment/visual QA outstanding. Existing legacy layout retained for essay-only publication. Next: contextual transcript editing and attribution, canonical layout and final acceptance.


### EP63 R1 — opening continuity repair — 1 January 2027 JST
Page commit `35763a6452b8f511e337315039391de3f17f1761` covers 00:00 to the 11:38 handoff (including Rob’s crossing turn). Rebuilt 21 timestamp blocks into 31 contextual named/recording turns, reducing 45 duplicated/fragmented labels to 31. Joined the Spotify playlist, moving right along, spite his face, and other interrupted passages; grouped longer turns into paragraphs. The full 1,889-word existing displayed dialogue/recording-marker stream matches exactly after whitespace normalization and speaker/timestamp markup removal; entire page outside the scoped segment is byte-identical, exact repository readback and original raw source blob check passed, timestamps chronological. New turn timestamps are original source cue anchors, not measured speaker onsets. Contextual Rob attribution extended through 11:33 from unambiguous continuation; prior names retained. Second-pass challenge: existing machine errors and previously omitted raw words (e.g. 07:37) remain, some inferred names/turn boundaries require listening, and the latter unpunctuated portion requires R3 punctuation/sense work. No source-fidelity certification, independent human/editor review or deployed browser QA. 125 later unnamed blocks remain; next R1/R2 checkpoint 11:38. Essay, layout, audio, results and raw source untouched. IN PROGRESS, NOT BIBLE APPROVED.


### EP63 contextual continuity checkpoint — 2 January 2027
11:38 through the opening of 17:11: replaced nine machine blocks with six named contextual turns; exact dialogue text preserved by equality check, no changes outside target range. Commit `502a28bc7c2597a1292fffc8a87a598e52c81a24`; exact repository readback verified. Recognition/punctuation cleanup, music boundary and audio/live visual QA outstanding; next unedited block 17:16. NOT APPROVED.


### EP63 continued — 2 January 2027
17:11–20:22 contextual speaker boundaries saved; commit `c185d9ff963b5e1b6218c31595781097773c045f`; exact readback and original dialogue equality verified. Next Robert contribution at 20:22 remains unedited. Punctuation, recognition and audio/live QA outstanding. NOT APPROVED.


### EP63 vote batch — 2 January 2027
20:22–25:58: 17 contextual named speaker turns saved; commit `76ee8660e9b4873a8210e4e5002cd12f8eedc3a5`. Exact source dialogue preservation and GitHub readback verified. Next unedited turn begins 'all right the done deal'. Recognition/punctuation cleanup, audio and live visual QA remain outstanding; not approved.


### EP63 Glam Racket batch — 2 January 2027
25:58–34:05: ten contextual named turns saved; commit `13137d5cb9fdf20eb4218bb7be56e2a3cfccc98e`. Exact dialogue preservation and GitHub readback verified. Next unedited turn 'Yeah, I'm with you.' Audio, recognition, punctuation and live visual QA outstanding; not approved.


### EP63 Bournemouth Runner batch — 2 January 2027
34:05–43:03: 14 contextual speaker turns saved; one panel interjection identity unresolved. Commit `6170153241220b888cd3210f698792a7cad2cf3b`; exact dialogue preservation and GitHub readback verified. Next unedited turn begins 'Stoat. S T O A T E.' Recognition, punctuation, audio and live visual QA outstanding; not approved.


### EP63 Bournemouth Runner vote — 2 January 2027
43:03–47:30: 16 contextual speaker turns saved; commit `d57a40eaa72a3865936e3dbc1b43c6588f8309d9`; exact dialogue preservation and GitHub readback verified. Author requests best-guess names without per-turn uncertainty labels; global disclosure remains. Next unedited turn 'I'm also going with Bournemouth'. Recognition, punctuation, audio and live visual QA outstanding; not approved.


### EP63 Unutterable batch — 2 January 2027
47:30–51:55: 18 contextual named turns saved; commit `a1381fe705f7f1f991263ad6f8c2896b2facb5d8`; exact dialogue preservation and GitHub readback verified. Next unedited turn 'Indeed. Tommy Trindar'. Recognition, punctuation, audio and live visual QA outstanding; not approved.


### EP63 Jingle Bell Rock batch — 2 January 2027
51:55–57:35: 18 contextual named turns saved; commit `2e290cb55591a33963828fb0329dbe9d933a1448`; exact dialogue preservation and GitHub readback verified. Next unedited turn 'No, we are going to'. Recognition, punctuation, audio and live visual QA outstanding; not approved.


### EP63 Christmas discussion batch — 2 January 2027
57:35–60:28: 11 contextual named turns saved; commit `eefcb50e7e8e7adf744132cc6285a0ccde787aad`; exact dialogue preservation and GitHub readback verified. Next unedited turn 'We were 28 years old.' Recognition, punctuation, audio and live visual QA outstanding; not approved.
