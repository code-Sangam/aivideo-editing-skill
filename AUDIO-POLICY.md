# 🎵 Audio Policy for AI Video Editor

This document explains the audio handling for different video types.

## 🎧 AUDIO RULES

### ✅ SCRIPT INPUT → NO VOICEOVER
When you provide: **Script text only**

The AI creates:
- **Visual animations** (kinetic typography, shapes, transitions)
- **Sound effects** (slam, pop, whoosh, etc.)
- **Optional background music** (soft synth pad)
- **NO voiceover track** (no text-to-speech)

**Use Cases:**
- Social media videos (Instagram, TikTok)
- Title sequences
- Visual presentations
- Background videos
- Motion graphics reels

---

### ✅ RAW VIDEO INPUT → VOICEOVER PRESERVED
When you provide: **Raw video or audio file**

The AI:
- **Preserves original voiceover** (your speaking)
- Adds **captions** (burned in)
- Adds **motion graphics** (overlay)
- Adds **sound effects** (SFX)
- **CUTS silences and mistakes**

**Use Cases:**
- Talking head explainers
- Interview videos
- Podcast intros
- Personalized presentations

---

### ✅ TOPIC INPUT → VOICEOVER GENERATED (Optional)
When you provide: **Topic keyword**

By default: **No voiceover** (visual-only motion graphics)
For voiceover: Use text-to-speech API (not included in skill)

---

## 📝 SOUND DESIGN BY VIDEO TYPE

### Motion Graphics (Script/Topic Input)
```javascript
score(k) {
  // Background music (never voiceover)
  k.drone(0, D, { gain: 0.1 });
  
  // SFX only
  k.play('slam', time, { gain: 0.7 });    // Text appears
  k.play('pop', time, { gain: 0.5 });      // Bullet appears
  k.play('whoosh', time, { dir: 1 });      // Scene change
  k.play('boom', time, { gain: 1.0 });     // Key moment
  k.play('marker', time, { dur: 0.2 });    // Highlight
}
```

### Explainer (Raw Video Input)
```javascript
score(k) {
  // Voiceover mode - music low, SFX soft
  const ac = new AudioContext();
  const k = kit(ac, { voiceover: true });
  
  // SFX at lower volume
  k.play('pop', time, { gain: 0.4, soft: true });
  
  // Background music very low
  k.music(start, end, { gain: 0.2 });
}
```

## 🎵 AVAILABLE SOUND EFFECTS

### By Category

| Category | Files | Use Case |
|----------|-------|----------|
| **Clicks/** | 6 files | Button presses, text slam |
| **Whooshes/** | 18 files | Transitions, scene cuts |
| **Pop/** | 6 files | Cards, bullets, highlights |
| **Risers/** | 5 files | Tension, hooks |
| **Money/** | 4 files | Success, growth |
| **Gear/** | 6 files | Tech, mechanical |
| **Data Collect/** | 5 files | Information |
| **UI Sounds/** | 25+ files | Interface, digital |

### SFX Mapping to Video Events

| Video Event | SFX | Options |
|-------------|-----|---------|
| Word/statement appears | `slam` | gain: 0.7-1.0, pan: -1 to 1 |
| Bullet point appears | `pop` | f: 700-900, gain: 0.5 |
| Scene transition | `whoosh` | dir: 1 (left→right) or -1 |
| Key number/result | `boom` | gain: 1.0-1.5 |
| Highlight important text | `marker` | dur: 0.2-0.3 |
| Counter increment | `tick` | f: 3000-5000 |
| Wrong/red X | `strike` + `stamp` | gain: 0.8-1.0 |
| Typing/keystrokes | `keys` | dur: 0.3-0.5 |
| Hook/buildup | `riser` | dur: 0.8-1.2, gain: 0.8-1.0 |
| Digital glitch | `glitch` | gain: 0.5-0.8 |

## 🎨 STYLE-SPECIFIC AUDIO EXAMPLES

### Creator Motion Graphics (No Voiceover)
```javascript
function scoreSound(k) {
  // Background half-time beat
  k.music(TL.hook.reps, TL.D, { bpm: 98 });
  
  // Hook slam sounds
  TL.hook.w1.forEach((t, i) => 
    k.play('slam', t, { gain: 0.65 }));
  k.play('boom', TL.hook.w2[1], { gain: 0.8 });
  
  // Transition whooshes
  k.play('whoosh', CUTS[0].t, { dir: 1 });
  k.play('glitch', CUTS[1].t);
  
  // Counter ticks
  k.play('tick', counterTime, { f: 4000 });
  
  // Final boom
  k.play('boom', TL.take.vol, { gain: 1.2 });
}
```

### Warm Canvas (With Voiceover)
```javascript
function scoreSound(k) {
  // Voiceover mode (music low under narration)
  // Slide sounds for cards
  k.play('slide', TL.ch1.title, { gain: 0.6 });
  
  // Tap sounds for bullets
  TL.skill.chips.forEach((t, i) =>
    k.play('tap', t, { gain: 0.5 }));
  
  // Very soft background drone
  k.voice(TL.old.title - 0.2, {
    type: 'triangle',
    f: 'D3',
    dur: TL.week.pills[2] - TL.old.title + 1.4,
    gain: 0.02,  // Very quiet
    bus: 'music'
  });
}
```

## 📏 VOLUME LEVELS

### For Motion Graphics (No Voiceover)
- **Music/Pad**: 15-25% gain
- **SFX**: 50-100% gain
- **Peak**: -6dB to -3dB

### For Voiceover Videos
- **Voiceover**: 100% (reference level)
- **Music**: 20-30% gain
- **SFX**: 30-50% gain, `soft: true` option
- **Peak**: -14 LUFS (YouTube standard)

## ✅ QUICK REFERENCE

```
SCRIPT INPUT → Visual + SFX only (no voice)
VIDEO INPUT → Preserve voice + add graphics/SFX
TOPIC INPUT → Visual + SFX only (no voice)

SOUND DESIGN:
- Always add some music/pad under visuals
- SFX for emphasis, not constant sound
- Keep it sparse (1-2 sounds per moment)
- No more than 2 sounds at once
```

---

## 🎯 WHEN TO USE VOICELESS AUDIO

✓ Social media (Instagram Reels, TikTok, YouTube Shorts)  
✓ Titles and intros  
✓ Background videos  
✓ Presentation slides  
✓ Product demos  
✓ Animated logos  

## 🎯 WHEN TO PRESERVE VOICEOVER

✓ Talking head videos  
✓ Interviews  
✓ Personal presentations  
✓ Explainer videos with voice  
✓ Podcast content  
✓ Instructional videos
## 🎚️ Recorded SFX from the supplied library

Recorded sounds in SFX/ are separate from the procedural sounds exposed as k.play(...). The style demos and engine/player.js render the procedural kit; they do not automatically select or play files from the folder.

When the edit calls for recorded effects, audition local candidates and use the actual files in an audio-file-capable timeline/mixer. For interface moments, audition SFX/Ui Sound Effects/UI Premium Open.wav, Ui Digital Click.wav, Ui Enter.wav, and SFX/Pop/Premium And Smooth Pop.wav. Choose to fit the event and style; filename alone is not proof of quality.

Place the transient on the shared visual timeline: clicks at the visible response, pops when a card settles, whooshes across transitions, and risers resolving on the reveal. Trim long tails, use short fades and controlled gain, duck below speech, and keep the mix uncluttered. Do not claim local recordings were included unless audible in the final render. If the available render path supports only procedural k.play(), state that accurately and use its style-matched score.

For topic videos, preserve the default of no generated voiceover. Keep supplied speech intelligible and follow the selected style's sound rules.
