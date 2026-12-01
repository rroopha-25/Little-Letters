# Little Letters ⭐

A calm, ad-free tracing and play app for ages 1–4. Children trace and write letters, numbers, shapes and lines, then play two small games. It runs in any browser, with no sign-up and no tracking.

<p align="center">
  <img src="docs/01-home.png" width="260" alt="Home screen">
  <img src="docs/03-trace-A.png" width="260" alt="Tracing the letter A">
  <img src="docs/05-trace-shape.png" width="260" alt="Tracing a shape">
</p>

## Why I built it

A friend's toddler was getting too much passive screen time. I wanted something a small child could use that is actually *doing* something: practising the strokes they will need for writing, learning letters and shapes, and hearing clear spoken words, while the screen stays on one activity instead of hopping to the next video.

Most kids' apps are loud, full of ads, or let a child tap away from the activity within seconds. This one keeps things quiet, minimal and clear, and keeps little hands on the task.

## Features

**Tracing and writing**
- Trace first (a glowing guide with numbered stroke order and an animated demo), then write from memory.
- Real grading: coverage when tracing; shape, proportion and stray-mark checks when writing. Writing a P for a B is rejected.
- English capitals, small letters and numbers; Tamil (vowels and consonants), Hindi (swar and vyanjan) and Spanish.
- Medium stroke width so fine details in Tamil and Hindi stay clear.

**Shapes and lines**
- Circle, square, triangle, rectangle, oval, star, heart, diamond.
- Down line, across line, slanted line, zigzag, wave and spiral: the pre-writing strokes for the youngest children.

**Games**
- **Shape Fit:** drag each shape into its matching hole.
- **Five Senses:** "Which one do you smell with?" and "Which one can you taste?" with big emoji answers.
- **Sound Pop:** hear a letter and pop the right bubble.

**Voice and rewards**
- Clear English narration: the letter name (A), or its sound (ah) with the Phonetics button, then "A for apple".
- Tamil, Hindi and Spanish are writing practice only, with no sound for now. Praise is always in English.
- Finishing an activity sets off falling stars and a happy sound, then asks to go on or try again.
- Gentle background music with an on/off switch.

**Built for little hands**
- **Kid lock:** the screen stays on the activity until a grown-up passes a quick maths check.
- Big touch targets, minimal text and a very simple home page.
- Works offline-friendly as a single static page. Add it to a phone's home screen for full screen.

## Screenshots

| Letters | Shapes | Tamil (silent) |
|---|---|---|
| <img src="docs/02-letters.png" width="220"> | <img src="docs/04-shapes.png" width="220"> | <img src="docs/07-trace-tamil.png" width="220"> |

| Shape Fit | Five Senses |
|---|---|
| <img src="docs/08-shape-fit.png" width="220"> | <img src="docs/09-five-senses.png" width="220"> |

## Run it

It is a static site. Open `index.html`, or serve the folder:

```bash
python3 -m http.server 8000
```

Host it anywhere static (GitHub Pages, Netlify, Cloudflare Pages).

## How it's built

- `index.html` is a single file with the engine, the stroke data and all screens.
- `audio/` holds the pre-generated English narration (Piper TTS, one clip per phrase) and a `manifest.json` that maps each phrase to its file.
- `source/` has the template, the stroke data and the generators: `build.py` injects the strokes into `template.html`, and `source/tts/gen_piper.py` makes the voice clips.
- Latin strokes are hand-authored; Tamil and Hindi strokes are skeletonised from Noto Sans glyphs, so their stroke order is approximate.

## Roadmap

Colours, counting 1–10, finger painting, animal sounds, trace-your-own-name, a sticker book for the stars, and a parent progress page. Good Tamil and Hindi voices are on hold until a natural-sounding option is found; real recorded voices would be ideal.

## Notes

A web page cannot block the phone's home button. For a fully locked session, use iOS Guided Access or Android screen pinning.
