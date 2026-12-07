# F.A.L.L.O.U.T. Production Process Bible

## Episode workflow

1. Find the original recording in Documents/Zoom by its episode number and keywords. Accept M4A, WAV or MP3. Decode through the end, record the source duration and checksum, and keep the original read-only.
2. Shorten detected gaps in conversation to about 200 ms. Review the song excerpts for dead air from skips and tighten verified near-silent breaks without clipping musical attacks or tails. Compare music levels with nearby speech.
3. Balance the voices, then compress and limit the mix. Use the original theme collection to select an unused ten-second excerpt for the intro and outro. Keep the selection on reprocessing.
4. Export 192 kbps stereo MP3 targeting −16 LUFS integrated and no peaks above −1 dBTP. Verify the decoded export duration against the edit and check playback near the end.
5. Generate a local Whisper Small EN transcript and draft the episode description, show notes and chapters. Keep timings aligned to the actual review export. Follow the [Master Episode Specification](EPISODE_MASTER_SPEC.md) for website editorial material.
6. Review the final audio, transcript and copy. Wait for explicit approval before publishing to Podbean or Patreon or updating the website.
7. Verify the published destinations and archive the approved MP3, transcript, notes and publication links. The publishing integrations are pending.

## Speech-level check before approval

- Measure the decoded MP3 in speech-only passages from the opening, middle and closing. Include short or quiet replies, expressive speakers and turns next to music. Log the time and measured LUFS for representative turns. Measure nearby turns on comparable windows so long pauses or music do not distort the comparison.
- Listen across speaker changes at a fixed playback volume. Flag a difference of about 3 LU or more between comparable turns for listening review, especially if a listener would need to turn up one voice. Keep intentional dynamics. When a speaker is hard to hear, apply targeted gain or automation, then recheck the transition to the next voice and to music.
- Remeasure the decoded export after corrections. The integrated episode level and true-peak ceiling are delivery checks. Speech-level consistency needs its own pass.

## Episode 190 checkpoint

Twelve speech windows in the latest review export measured −19.6 to −16.2 LUFS. The opening exchange at 00:10 was the quietest at −19.6 LUFS, and two later windows measured −16.2 LUFS. This flags the opening for listening review. The loudest sampled speech peaks were −1.9 dBTP. The episode-wide measurement was −16.26 LUFS and −1.66 dBTP. This check did not change the audio.
