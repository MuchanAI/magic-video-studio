# Step 9 — Check the Whole Film Yourself, Fix Every Bug

## What this step is

The "gate" is the final check before you share a video. You watch
the whole film, run a few measurements, and fix everything you find
— BEFORE anyone else sees it. This is a permanent rule: never hand
over a film with a bug you already know about.

## Why it matters

We once handed over a film with a subtitle line appearing during the
wrong shot. The viewer found it in seconds. Checking it ourselves
first would have taken five minutes. The gate is those five minutes.

## Do this — the checklist

Watch the whole film from start to end, on your phone, with sound on.
Then run these checks:

1. **Black frames: 0.** No frame in the film should be fully black
   (except a deliberate fade). Run the script:
   `bash scripts/check_video.sh your-film.mp4`
   It prints the number of black frames. It must be 0.
2. **Loudness: about -16 LUFS, true peak below -1 dB.**
   The same script prints these numbers. If the film is much louder
   or quieter, fix the mix, do not just turn the volume knob.
3. **Transcription: every sentence, in order.** Play the film's
   audio into a speech-to-text tool. Every sentence from your
   storyboard must appear, in order. Small mistakes (a similar
   sounding word) are normal. A missing sentence is a bug.
4. **Subtitle timing: check three moments.** The first subtitled
   sentence, one in the middle, and the last one. The words must
   appear when the voice says them. No group may appear during the
   wrong sentence.
5. **Numbers and labels: read every number on screen.** Is the year
   right? Is the amount right? Does any label cover the moon, the
   hero's face, or another word? Move it if it does.
6. **Pictures: look at every shot for 3 seconds.** Is the hero
   readable? Is anything too dark to see on a phone? Is anything
   covering something important? Is the style the same in every shot?
7. **Sound: listen with your eyes closed for 10 seconds.** Do you
   hear the voice clearly? Is the music too loud? Is there a click,
   a buzz, or a sudden silence?
8. **Give it a score out of 100.** Be honest. A film with known
   picture problems cannot score above 85, no matter how good the
   sound is. Write the score and the reasons down. If the score is
   below 70, fix the biggest problem and check again.

**Done looks like:** the checklist is all green, the score is
written down with reasons, and you watched the film twice — once
to find problems, once after fixing them.

## What can go wrong

- **Checking only the start.** Bugs hide at the end. Fix: watch
  the whole film, every time.
- **"It looks fine on my big screen."** Your viewers watch on
  phones. Fix: check on a phone.
- **Fixing one bug and creating another.** You move a label and it
  covers something else. Fix: after every fix, re-run the checks
  that touch that area. Do not assume.
- **Hiding a problem instead of fixing it.** Covering a watermark
  with a black bar is fine. Claiming a moving shot moves when it
  only zooms is not fine. Say what is true.

## With Muse / With Codex

Ask: "Run the full gate on this film: black frames, loudness, true
peak, transcription against my sentences, subtitle spot-checks at
three times, and a per-shot picture check. Give me a list of every
bug you find, fix them, and re-run the gate. Do not hand it back
until the gate is green — and tell me honestly what is still not
perfect."
