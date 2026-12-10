# Step 8 — Add Subtitles (Words on Screen)

## What this step is

Subtitles are the words of the story, shown on screen as the voice
says them. In our films, they appear one small group of words at a
time, each group popping in gently and staying.

## Why it matters

Many people watch with the sound off. For them, the subtitles ARE
the film. And even with sound on, good subtitles help people follow
a fast or quiet voice. Bad subtitles — wrong words, wrong timing,
words covering the picture — ruin a good film in seconds.

## Our subtitle recipe (the standard)

This is the recipe we tested four ways and kept. Use it as your
default. (A light-paper story film and a dark science film have
their own recipes — see the notes at the bottom.)

- **Where:** the words live in a black band at the bottom of the
  screen. The picture is made smaller to make room: on a 1280 by
  720 screen, the picture is 1066 by 600 in the middle, with a
  30-pixel black bar on top, a 90-pixel black bar at the bottom,
  and 107 pixels on each side. The words never cover the picture.
- **How they look:** white words. Important words in lamp-gold
  (the colour code is `#F2C14E` — a warm gold) or red (`#E63B3B`)
  for danger and loss. Font: a bold serif font, size 32 on a
  1280 by 720 screen. At most 2 lines. At most 14 characters
  per line.
- **How they sit:** centred, stuck to the very bottom of the
  screen (in subtitle files this is called "bottom-aligned, margin
  2"). One line and two lines both sit on the same bottom edge.
  The bottom of the letters sits about 4 to 7 pixels above the
  edge of the screen — that is the letters' own empty space, not
  a mistake. Do not push them lower or the letters will be cut off.
- **How they appear — word by word, popping:** split each sentence
  into small word groups of 2 to 4 characters (in English, 1 to 3
  short words). Never split a name or a fixed phrase. Punctuation
  stays with the word before it. Each group appears at the moment
  the voice says it. It pops in over 120 milliseconds — it starts
  15 percent bigger, then settles to normal size — and stays there.
  The earlier groups stay on screen. We tried four ways: one
  character at a time, typewriter, karaoke colour-fill, and
  word-by-word pop. Word-by-word pop won: it is the calmest to read
  and it follows the voice best.
- **The last sentence:** the final sentence of the film is NOT
  burned into the picture. Leave the ending clean.

## Do this

1. Write out every sentence the voice says, with its start time.
   (You have these from Step 6, because you recorded one file per
   sentence.)
2. Split each sentence into word groups (2 to 4 characters, or 1 to
   3 short English words). Mark the important words gold and the
   danger words red.
3. Build the subtitle file. The script `scripts/make_wordpop_ass.py`
   takes your sentences and times and builds the file for you. Run
   it, then open the file and read it: every group should appear
   inside its own sentence's time. If a group appears during the
   wrong sentence, the timings are wrong — fix them, do not ship it.
4. Watch the film and check three moments: the first sentence, a
   middle sentence, and the last sentence with subtitles. The words
   must appear exactly when the voice says them. If they are early
   or late by more than a third of a second, fix the timings.
5. Check on your phone: can you read the words easily? If the
   gold words are hard to read, they are too pale — make them
   brighter, not bigger.

**Done looks like:** every word group appears when the voice says
it, no group appears during the wrong sentence, no words cover the
picture, and the last sentence has no subtitles.

## Two other recipes (use only for these films)

- **Light-paper story film:** ink-brown words on the paper picture
  itself (colour `#2a211a`), bold serif, size 64, placed in the
  lower third of the picture, not in a black band. White words only
  on dark scenes. Long sentences are split into two short timed
  lines — never three lines.
- **Dark science film:** no burned subtitles at all by default.
  Picture plus voice plus music. We tested subtitles on and off:
  big words covered the gold formulas. No subtitles was cleaner.

## What can go wrong

- **Subtitles from the wrong sentence.** This happened to us: one
  line's words popped up during an earlier shot. Fix: build the
  subtitles one line at a time, each locked inside its own
  sentence's time. Check it before you share.
- **Whole sentence appears at once.** It feels dead. Fix: use the
  word-by-word pop.
- **Words cover the hero's face.** Fix: keep the words in the black
  band. Never put words over the picture.
- **Too many words per line.** Fix: at most 14 characters, at most
  2 lines. Cut the sentence, do not shrink the font.

## With Muse / With Codex

Ask: "Here are my sentences and their start times. Split each one
into word groups, mark the important words gold and the danger words
red, and build the subtitle file. Then check that every group starts
inside its own sentence, and show me the three spot-check frames."
