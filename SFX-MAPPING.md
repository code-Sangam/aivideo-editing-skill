# SFX Mapping for AI Video Editor

This document maps the synthesized sound effects (defined in each style's `base.js`) to equivalent pre-recorded sound effects from the SFX folder for full audio integration.

## 🎵 Sound Effects Kit (Synthesized)

The AI Video Editor uses synthesized sound effects defined in each style's `base.js`. These generate audio procedurally using Web Audio API's oscillator and noise methods. **All SFX are fully integrated in the video output.**

### Core Sound Types

| Synthesized Sound | Description | Category in SFX Folder | Matching Files |
|-------------------|-------------|------------------------|----------------|
| `slam` | Text impact: tight low thump with papery crack | Clicks | `Cinematic Click.wav`, `Click(1).wav`, `Click 2.wav` |
| `pop` | Pop for cards, chips, bullets | Pop | `Normal Pop.wav`, `Smooth Pop.wav`, `Premium And Smooth Pop.wav` |
| `tick` | Counter ticks (fast) | Clicks | `Click_2.wav`, `High Click.wav` |
| `click` | UI click sound | Clicks | `mouse-click-198485.wav`, `Ui Click.wma`, `Ui Click Digital 03.wav` |
| `whoosh` | Scene transitions, whip pans | Whooshes | `Fast Whoosh.wav`, `Cinematic Fast Whoosh.wav`, `Smooth And Fast Whoosh.wav` |
| `riser` | Building tension, hook buildup | Risers | `Riser.wav`, `Premium Riser.wav`, `Smooth Riser.wav` |
| `glitch` | Digital artifacts, scene cuts | Ui Sound Effects | `Ui Glitch Click.wav`, `Ui Granular, Button, Select.wav` |
| `marker` | Highlighter swipe, marker drag | Clicks | `Cinematic Click.wav` (high frequency variant) |
| `strike` | Red strike-through line | Clicks | `High Click.wav` (sharp sound) |
| `stamp` | Rejection stamp sound | Clicks | `Cinematic Click.wav` (heavy impact) |
| `keys` | Typing keyboard | Clicks | `Ui Beatbox Click 01.wav`, `Ui Click Digital 03.wav` |
| `send` | Message sending | Clicks | `mouse-click-198485.wav` |
| `boom` | Big impact, number lock | Pop | `Premium And Smooth Pop.wav`, `High Volume Money.wav` |
| `shimmer` | Special sparkle effect | Whooshes | `epic-fast-whoosh-345469.mp3` |
| `sparkle` | Small highlight | Pop | `Normal Pop.wav`, `Sweet UI Open.wav` |
| `ping` | Incoming message/alert | Whooshes | `Simple Whoosh.wav` |
| `tapeStop` | Tape stop reversal | Risers | `Premium Riser.wav` |
| `hiss` | Ambient noise, drone | Gear | `Fast Gear.wav`, `Soft Gear 1.wav` |

## 📁 File Organization

```
skill/
├── SFX/
│   ├── Camera Shutters/
│   │   └── Camera Shutter.wav
│   ├── Clicks/
│   │   ├── Cinematic Click.wav
│   │   ├── Click (1).wav
│   │   ├── Click 2.wav
│   │   └── High Click.wav
│   ├── Data Collect/
│   │   ├── Data Collect.wav
│   │   └── Cinematic Data Collect.wav
│   ├── Gear/
│   │   ├── Fast Gear.wav
│   │   └── Smooth And Premium Gear.wav
│   ├── Money/
│   │   ├── Cinematic Money 1.wav
│   │   └── High Volume Money.wav
│   ├── Pop/
│   │   ├── Normal Pop.wav
│   │   ├── Smooth Pop.wav
│   │   └── Premium And Smooth Pop.wav
│   ├── Risers/
│   │   ├── Riser.wav
│   │   └── Premium Riser.wav
│   ├── Ui Sound Effects/
│   │   ├── Ui Click.wma
│   │   ├── Ui Click Digital 03.wav
│   │   ├── Ui Glitch Click.wav
│   │   └── Ui Beatbox Click 01.wav
│   └── Whooshes/
│       ├── Fast Whoosh.wav
│       ├── Cinematic Fast Whoosh.wav
│       └── Simple Whoosh.wav
```

## 🔊 Usage in story.js

When implementing `story.js` for any style, use the `score(k)` function:

```javascript
function scoreSound(k) {
  // Hook scene
  k.play('slam', 0.5, { gain: 0.7 });
  k.play('whoosh', 1.2, { dur: 0.3, dir: 1 });

  // Steps
  k.play('pop', 3.0, { f: 900 });

  // Counter
  k.play('tick', 15.5, { f: 5000 });

  // Takeaway
  k.play('boom', 20.0, { gain: 1.2 });

  // Music track (optional)
  k.music(5.0, 25.0, { bpm: 98, gain: 0.6 });
}
```

### Available Options for k.play()

| Option | Type | Description |
|--------|------|-------------|
| `gain` | number | Volume 0.0-1.0 |
| `pan` | number | Stereo position -1.0 (left) to 1.0 (right) |
| `dur` | number | Duration in seconds |
| `soft` | boolean | Enable voiceover mode (55% volume) |
| `dir` | number | Direction for whoosh (-1 left, 1 right) |
| `top` | number | Top frequency for filtering |
| `f` | number | Frequency for pitch |
| `verb` | number | Reverb amount 0-1 |
| `color` | string | Noise color: 'white', 'pink', 'brown' |

## 🎯 Style-Specific SFX Usage

### Creator Motion Graphics Style
- **Music**: `k.music()` - Background beat at 98 BPM
- **Voiceover mode**: Keeps music low, soft sounds at 55% volume
- **Key sounds**: slam, pop, tick, click, whoosh, riser, glitch, marker, strike, stamp, keys, send, boom, shimmer, sparkle

### Warm Canvas (Talking Head) Style
- **Subtle palette**: slide, tap, swell for tactile feel
- **Soft paper slides** for cards and chips
- **Low wooden taps** for list items
- **Breathy swell** for transitions

## 🎧 Audio Pipeline

All generated videos include SFX through:
1. **Render-time**: SFX embedded during `python scripts/render.py`
2. **Preview**: Live audio in the localhost server
3. **Output**: `final.mp4` with audio track

### Starting the Local Server with Audio
```bash
python server.py --port 8080
# Open: http://localhost:8080
# Audio is enabled by default - press 'M' to toggle
```

## 📝 Quick Reference

```javascript
// Text/Screen events
k.play('slam', time, { gain: 0.7 });     // Main text hits
k.play('pop', time, { f: 640 });         // Card appearances
k.play('tick', time, { f: 3800 });       // Counter updates

// Transitions
k.play('whoosh', time, { dur: 0.3, dir: 1 });  // Scene changes

// Emphasis
k.play('boom', time, { gain: 1.0 });     // Big moments
k.play('marker', time, { dur: 0.25 });   // Highlights
k.play('sparkle', time);                 // Magic effects

// Background
k.music(start, end, { bpm: 98, gain: 0.5 });
k.drone(start, end, { gain: 0.3 });
```
## 🎛️ Recorded file selection and actual playback

The mappings above describe synthesized sounds and candidate recordings, not automatic links from k.play() to the files. The style kit synthesizes audio; recorded assets under SFX/ need an audio-file track in a renderer/editor to appear in the final MP4.

For premium UI/interface events, audition SFX/Ui Sound Effects/UI Premium Open.wav, Ui Digital Click.wav, Ui Enter.wav, and Ui Granular, Button, Select.wav. For cards, audition SFX/Pop/Premium And Smooth Pop.wav. For transitions, audition SFX/Whooshes/Smooth And Fast Whoosh.wav or Cinematic Long Whoosh.wav. These are candidates; select by listening and match the style.

Make a cue sheet with event, exact timeline time, asset path, trim in/out, gain, fade, and pan. Align a click with the visible response, a pop with the card landing, and a whoosh with the transition. Keep cues sparse and avoid clipping or excessive overlap. Use the same timeline as the animation and narration. Report only sounds actually present in the final audio.
