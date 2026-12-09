# F.A.L.L.O.U.T. Production Process Bible

## Episode workflow

### Find, edit and verify the audio

1. Find the original in Documents/Zoom by episode number and keywords. Accept M4A, WAV or MP3.
2. Record the source path, duration and checksum. Keep the original read-only.
3. Decode the source through the end. Work from the original rather than any previous export.
4. Shorten detected conversational gaps to around 200 ms. Listen across edits for clipped words.
5. Tighten near-silent skips within song excerpts. Preserve attacks and tails.
6. Compare music levels against nearby speech. Listen to comparable speech turns at a fixed volume and adjust hard-to-hear presenters.
7. Choose fresh ten-second cuts from the existing Fall themes for the intro and outro. Record the offsets and reuse them if the episode is reprocessed.
8. Compress, limit and normalize. Export a 192 kbps stereo MP3 targeting −16 LUFS integrated and a −1 dBTP ceiling.
9. Decode the exported MP3. Check its loudness, true peak, and duration against the edit. Listen near the end and confirm the closing exchange and outro are there.

### Write the episode and make the cover

10. Run local Whisper Small EN on the final edit. Keep transcript timestamps aligned to the audio.
11. Pull out the matchups, memorable exchanges and quotes. Write the title, blurb, show notes and chapters. Put the Patreon link in the blurb. Follow the [Master Episode Specification](EPISODE_MASTER_SPEC.md) for website editorial material.
12. Put the audio and blurb in the local review preview.
13. Pick the Fall sleeve reference with the producer. Iterate on the cover lettering, artwork and quotes together, then add the accepted cover to the preview.
14. Prepare the Podbean cover variant as a square JPG or PNG, 1400–2048 pixels per side and under 2 MB.

### Human review order

1. **Audio first.** Send the finished review MP3 or player. Pause for the producer to listen and approve the audio before requesting a blurb check.
2. **Blurb second.** Present the episode title and blurb for review. Resolve any copy edits before requesting artwork approval.
3. **Artwork third.** Present the cover for approval and bank the accepted version. Record any approvals already given, so the producer does not have to repeat a check.

Keep explicit launch approval as the final publishing gate.

### Draft, approve and launch

15. Check the existing browser sessions for Podbean, Facebook, Threads, X and Bluesky. Reuse the signed-in sessions and verify the posting identity before composing. A Chrome login and a Codex side-panel login can be separate. Ask the producer to sign in only if a session expires, is signed out or the platform requests verification.
16. Verify the Podbean dashboard is O.U.T/O.F.F. and shows the expected episode history. Use OUTOFFPOD, whose login address has no dot before the numerical suffix.
17. Upload the approved MP3, title, expanded blurb and cover. Save as a draft. Reopen it and check the filename, title, image and full blurb, including the Patreon link.
18. Wait for explicit launch approval. Publish to the approved destinations only.
19. Open the public Podbean episode. Verify the title, cover, blurb and link. Start playback and verify the expected runtime.

### Share and archive

20. Prepare the social caption with the full episode title on the first line so it appears before “See more.” Follow it with the matchups and a short hook.
21. Paste the direct public episode URL and wait for the platform’s link card. Check that the card shows the correct episode title and cover where supported.
22. Share to the requested Facebook groups and social accounts. Check group rules and existing posts before submission. Keep admin-pending submissions distinct from live posts.
23. Open each published post and record the permalink or the reason publication is pending.
24. Archive the approved MP3, transcript, show notes, artwork and publication links. Update this Bible with verified changes.

## Speech-level check before approval

- Measure the decoded MP3 in speech-only passages from the opening, middle and closing. Include short or quiet replies, expressive speakers and turns next to music. Log the time and measured LUFS for representative turns. Measure nearby turns on comparable windows so long pauses or music do not distort the comparison.
- Listen across speaker changes at a fixed playback volume. Flag a difference of about 3 LU or more between comparable turns for listening review, especially if a listener would need to turn up one voice. Keep intentional dynamics. When a speaker is hard to hear, apply targeted gain or automation, then recheck the transition to the next voice and to music.
- Remeasure the decoded export after corrections. The integrated episode level and true-peak ceiling are delivery checks. Speech-level consistency needs its own pass.

## Episode 190 checkpoint

Twelve speech windows in the latest review export measured −19.6 to −16.2 LUFS. The opening exchange at 00:10 was the quietest at −19.6 LUFS, and two later windows measured −16.2 LUFS. This flags the opening for listening review. The loudest sampled speech peaks were −1.9 dBTP. The episode-wide measurement was −16.26 LUFS and −1.66 dBTP. This check did not change the audio.

## EP190 production record — Four Songs and a Cake!

Banked on 8 December 2026. The audio, blurb and cover were accepted in the local preview. This record identifies the files to use for the release; the episode has yet to be published.

### 1. Find and protect the source

- Original recording is `fall 190 lee kicker.m4a` in Documents/Zoom. FFmpeg decoded it through 1:12:25.899. Use the original recording for every new audio pass and write to a fresh output. Record the source SHA-256 before work and check it again after rendering. The original and theme collection both passed readback.
- The studio suggests compatible recordings with “fall” in their filenames. Check the episode number and keyword before picking a source. M4A, WAV and MP3 imports have been tested. Preserve enough information to identify the original if similar copies exist.

### 2. Edit the conversation, music and theme

- Decode to 48 kHz stereo PCM. Detect conversation gaps of at least 0.32 seconds below −45 dBFS. Preserve about 0.2 seconds of each detected gap. For EP190 this shortened 535 gaps. Keep a sample-counted record of removed time and check it against the decoded export.
- Review the specific song playback passages separately. Measure each clip against nearby speech before making any level changes. The revised EP190 music windows measured −14.4 to −13.5 LUFS and were already above nearby speech, so no song boost was applied. For track skips, inspect near-silence on the review timeline and cut only the verified breaks. EP190 uses the 13 breaks logged in `work/190-music-gaps.json`; the timestamps are relative to the edited body before the ten-second intro. Each break was shortened to about 35 ms. This removed 1.816 seconds. The final music-window rescan found no quiet interval of 100 ms or longer below −56 dBFS. Do not apply this tighter setting across conversation or indiscriminately to music.
- The studio uses FFmpeg dynamic leveling and a 3:1 compressor, followed by limiting and two-pass loudness normalization. Recheck quiet replies and voice changes on the decoded MP3 at a fixed playback volume, using the speech-level check above. On EP190, 12 sampled speech windows measured −19.6 to −16.2 LUFS. The opening exchange at 00:10 was quietest and was flagged; the accepted cut retains that opening level.
- The source theme collection is `fixed fallout all themes (online-audio-converter.com).mp3` in Downloads. Reserve a different uninterrupted ten-second selection for each new episode and retain it on reprocessing. The studio keeps that selection in `work/theme-selections.sqlite3`. EP190 uses **35:00–35:10** at both ends. The selected music was faded in and out, and both ends of the export were matched back to the source excerpt.
- Final decoded master runs **1:08:43.931** at **192 kbps stereo, −16.26 LUFS integrated and −1.66 dBTP**. Total time removed from the original body was 4:01.967; the intro and outro add 20 seconds. Decode and seek near the end so a cut-off or missing sign-off cannot pass solely on the basis of a filename or a loudness reading.

### 3. Prepare the transcript and blurb

- Transcribe the episode locally with Whisper Small EN. Keep its raw timestamped output, then update timings to match the actual review export. For EP190, the cues and chapter markers were shifted by the ten-second intro and adjusted for the 13 music cuts. The final review SRT has 1,592 cues, beginning at 00:10 and ending with the sign-off at 1:08:33.304. This is the machine transcript. Website speaker attribution and editorial cleanup follow the Master Episode Specification.
- Use the [Podcast Blurb Bible](https://docs.google.com/document/d/1b503rt3VY-al7OxoLhG5N6GkqdPeAmARxbpI1PdIduo/edit). Use the EP189 structure: “T’neet!!”, bold matchups up front, the guest or quiz afterwards, then the usual sign-off. Give each matchup one short paragraph with specific details the recording supports. EP190 uses the feedback and The Tube, the Stirling Albion or Burnley exchange, and Lee’s cake quiz. Keep the show’s own humour, opinions and the occasional earned exaggeration. A plain transcript report loses the voice; generic hype and invented punchlines lose the trust. Read the copy aloud as the final GLC.
- Put the approved blurb **directly below the player** in the local preview. Keep the [Patreon link](https://www.patreon.com/c/FALLOUTPODCAST238) with the wording “Cash for questions on Patreon!” before the sign-off. The accepted copy is the HTML blurb in `190-site-preview.html`. The show-notes Markdown predates the final blurb revision and remains useful for the chapter timings.

### 4. Make and verify the cover

- Continue the Fall sleeve-parody series. Confirm the sleeve to use with the user and work from the supplied original cover or crop. Keep the original sleeve’s visual structure, title placement, paper texture and balance between light pen and heavy ink. EP190 uses *Hex Enduction Hour* as the visual reference.
- Use the show’s own character artwork as the identity reference. Al is the pink-faced, bald figure with square glasses. The other visual cues used here are spiky hair, headphones and the tilted beret. The approved inset combines the four hints into one thin, branching rune inside the small pale disc in the original upper-right position. The olive-green triangular surround remains; the loose pencil scratches between the quotes were removed.
- Use checked fragments from the episode to supply the sleeve writing. EP190 keeps the green F.A.L.L.O.U.T. PODCAST headline, **(2hr?) (3h?) (4??)** at the top and **HAVE A BLEEDING GUESS** in heavy ink as a sleeve reference. The final changes removed the banter line and used “My peculiar brand of ignorance” and “Close your eyes, you wouldn’t notice a difference.” Keep successive drafts as separate files and switch the preview to the selected one only after checking the image, spelling and link.
- The accepted PNG is **1254 × 1254 px**. The preview shows it below the blurb, at its natural square aspect ratio. Keep the preview, its MP3 and its PNG in the same directory so the relative references resolve.

### 5. Identify the accepted files and release status

The accepted local files are in the Episode 190 chat workspace’s `outputs/` directory. Match these hashes if several revisions are present.

| Role | Filename | SHA-256 |
| --- | --- | --- |
| Approved audio | `190-music-checked.mp3` | `d668a756ac59a5d504d201fd49d2d89a075057925c3b9326b1c4ec40e8b228c0` |
| Synced machine transcript | `190-transcript-music-checked.srt` | `83e64b4e1c9452874254bbe902a7436f12fbf70d9936fd7053d63251845c9d61` |
| Sync and chapter notes | `190-show-notes-music-checked.md` | `e5f0b27f0d38e10574e593877154bae67b58d49958237a391cbf5b425ae21044` |
| Approved artwork | `190-cover-hex-combined-rune-v2.png` | `4839c43d6e14667107e92a38c4c2f3c834f35c4cb7ae62b96878ac8e574ef40e` |
| Local audio, approved blurb and artwork preview | `190-site-preview.html` | `3f5ecbaf40d81b441674e05b9cdca1d3b67fd868dc115898d5c8b5b7ba1f0efb` |

The accepted local package was banked. On 8 December 2026, EP190 was saved as a draft in the O.U.T/O.F.F. Podbean channel. The saved form shows the title **F.A.L.L.O.U.T. PODCAST EP190 — Four Songs and a Cake!**, the full `190-music-checked.mp3`, and the expanded blurb from `190-site-preview-expanded-blurb.html`, including the two matchup headings, Lee’s cake quiz and the Patreon link. The approved cover was resized and exported as `190-cover-podbean-1600.jpg` to fit Podbean’s 2 MB image limit.

Before uploading, verify the Podbean dashboard shows O.U.T/O.F.F. and the expected episode history. A similarly named channel can appear in a separate session. Use the OUTOFFPOD sign-in address with no dot before the numerical suffix. Save the episode as a draft and reopen it to verify the media and description. EP190 was published to Podbean on 8 December 2026 after explicit approval. The [public episode page](https://falloutpodcast3557.podbean.com/e/fallout-podcast-ep190-%e2%80%94-four-songs-and-a-cake/) showed the episode title, artwork, full blurb and Patreon link. The public audio player started and showed 0:01 elapsed with 1:08:42 remaining. The approved local MP3 listed above is the archived release master.

### EP190 social distribution

- [Threads](https://www.threads.com/@oleary1599/post/DgsE5aLH0Yk), [X](https://x.com/falloutpodcast1/status/2130294388744171717) and [Bluesky](https://bsky.app/profile/falloutpodcast.bsky.social/post/3n45y3cf4ok25) were verified live.
- Facebook shares were submitted in Agents of The Fall, The Fall – an album a day, Mark E. Smith & The Fall: It’s not Repetition, it’s Discipline, The Fall, The Mighty Fall, and New Wave & Post Punk Review. The Mark E. Smith Tribute Page submission was last seen pending admin approval. FallNet was paused.

### EP190 website draft

The local `outputs/190-website-draft.html` combines the approved blurb, cover, 1:08:43.931 release audio, ten chapter entries, public Podbean link and timestamped Whisper source. Local checks verified the asset references, episode links, chapter count and decoded audio duration. The public archive page and index update are pending the Master Episode Specification's editorial transcript review, critical essay and confirmed matchup results.

The checkpoint branch now contains the [Episode 190 listening page](episodes/190-four-songs-and-a-cake.html) and the full [1,592-cue Whisper source](transcripts/ep190-whisper.srt). The page uses the public Podbean player and square cover plus the archive styles. The main archive has not been updated.

Round 1 expanded the checkpoint page with the essay “What a Score Can’t Tell You,” all 1,592 Whisper cues in 14 timestamped sections, and both bracket results. The closing recap at 1:05:40–1:05:56 gives two 5–1 decisions, with Smile over Frenz and Kicker Conspiracy over R.O.D. The page was verified by exact repository readback. Transcript wording and attribution, audio-based confirmation, and live rendering remain for editorial review before updating the public archive.

Round 2 copyedited 00:00–10:00 against the original timestamped Whisper source. Corrected track names, the round and track count, aligned conversational paragraphs and speaker turns, marked the intro and Frenz excerpt as music, and flagged unresolved words and references for listening. Attribution is contextual, not audio-verified. Verified the saved page by exact repository readback and checked the transcript from 10:00 onward and the results section were unchanged. Continue at 10:00 and revisit the marked audio passages before final approval.

Round 3 copyedited the cues starting at 10:01 through 19:58, covering the two songs’ earlier rounds, the TV and LP versions of Smile, and Stu’s comments. Marked the on-air lyric readings and flagged uncertain words, references and interruptions. Speaker identification remains contextual. Verified exact repository readback and confirmed the transcript from 20:01 onward and the results section were unchanged. Resume at 20:01.

## Bside the Bsides cover workflow

1. Confirm the series episode number from the recording and identify the album. Pull up the immediately preceding published episode’s cover as the typography and logo reference.
2. Find the official album sleeve and, when possible, the complete source artwork from the artist or other documented source. Compare crops, scale, figure and background before choosing an alternate view. The cover should feel like the other side of the same sleeve.
3. Choose the alternate crop with the producer. For Blur’s *13*, use the lower part of Graham Coxon’s [The Apprentice](https://www.grahamcoxonart.com/the-apprentice), with just the bottom edge of its ochre backdrop visible. The red belongs to the full painting. Use [Episode 5’s cover](https://falloutpodcast3557.podbean.com/e/bside-the-bsides-%e2%80%94-episode-5-blur-st/) as the series reference.
4. Add the blue blur logo and stacked Bside the Bsides wordmark. Review position, weight, size and clearance at thumbnail size. Save each pass separately. The accepted *13* version uses the original figure position, a slightly smaller top-left blur logo, heavier stacked lettering at bottom right, and a reduced skull at bottom left.
5. Bank the approved cover separately, prepare a square upload JPG, and use that exact version in the local review and Podbean draft. Keep the earlier variants available for reference.

### Bside the Bsides Episode 6 — Blur’s 13

Approved cover: `outputs/blur-13-cover-approved.jpg`, 1600 × 1600, SHA-256 `8473e45eac54c58f0e0883b7cf23c01264f70af61059ac23adaf8d435555fd94`. Audio: `outputs/blur-13-7s-review.mp3`, 1:11:29.093, 192 kbps stereo, −16.3 LUFS, −1.8 dBTP. Twenty cuts from on-air playback form a seven-second collage at each end. Machine transcript: `outputs/blur-13-transcript-7s.srt`; timestamps shifted seven seconds to match the intro. Wait for the user’s launch approval before public release.

### Blur’s 13 — human review sign-off, 9 December 2026

- **Audio approved.** Bank `outputs/blur-13-stronger-review.mp3` (SHA-256 `a34aead10029964ea781d9e9f135e18b1b74e71f46df8718c23662c5e085643d`). Compared level-matched samples before applying the selected stronger room-sound reduction to shared dialogue, with the identified music passing around that treatment. Verified 1:11:29.093, 192 kbps stereo, −16.5 LUFS, −1.9 dBTP, closing speech and both seven-second collages.
- **Blurb approved.** Use the `13 + 6!!` copy in `outputs/blur-13-episode-review-v13.html`. Keep the clues in the body, then list the six tracks at the end without spoiling the results.
- **Artwork approved.** Use the banked `outputs/blur-13-cover-approved.jpg` documented above.
- Next, save and verify the Podbean draft in O.U.T/O.F.F. Obtain explicit launch approval before publishing.


## Bside the Bsides Episode 6 website release — 9 December 2026

The Round 10 companion page was approved for publication and deployed to [Episode 6: 13!](https://boleary1599-wq.github.io/fallout-podcast/bside-the-bsides-13.html). It includes the Bside the Bsides logo above the episode title, approved cover, embedded Podbean audio, the 1,881-word essay “How Much Song Does Blur Need?” by Kit Vale (pen name), all 654 transcript cues open by default, episode results, and the listener vote.

For GLC FALL, start with the whole episode transcript. Use the B-sides to carry the argument and bring in the album and wider conversation wherever they sharpen a musical judgment. Check word choice, sentences, paragraphs, tone and the substance of the argument. Write independent criticism with no host names and no song-by-song sections. Mark speculation and credit outside factual sources. Show the complete essay for approval before publishing it.

Live readback verified the essay heading, loaded cover, all 654 cues through the outro, three results rows, and working embedded playback. The live page had no horizontal overflow in the 349 px viewport tested. The published page matches the approved Round 10 preview.

### GLC FALL — check the essay for disguised track-by-track writing

Check the paragraph outline as well as the headings. If the outline reads like the track list, the essay still has a song-per-section structure even as continuous prose. Flag runs of consecutive paragraphs that each introduce, assess and leave behind one song. Rebuild those passages around a disagreement, a musical decision or a comparison. Let songs recur where a later example changes the earlier judgment. The B-sides can carry the argument, with the album and the whole episode transcript supplying context and counterexamples. A track can have a close-reading paragraph when it earns that space inside the larger argument.

For transcripts, use speaker names only where the audio or isolated tracks support the attribution. Split cues that contain a speaker change and keep unverified passages explicitly unassigned. Keep the full transcript visible on the page.
