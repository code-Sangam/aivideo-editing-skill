# Professional Motion Graphics AI Skill

A complete skill for generating professional motion graphics from any topic. This skill contains all the assets needed for 7 different motion graphics styles, font resources, styling guidelines, animation code, and sound effects.

## 🆕 NEW FEATURES

| Feature | Description |
|---------|-------------|
| **🔊 Full SFX Integration** | 76+ pre-recorded sound effects + synthesized audio fully mixed into final.mp4 |
| **🌐 Local Server with Audio** | Preview videos at `http://localhost:8080` with real-time SFX playback |
| **🔥 Strong Scroll-Stopping Hook** | Optional powerful opening that stops viewers from scrolling |
| **🔍 Auto Topic Research** | Searches internet and generates structured scripts from any topic |
| **⏱️ Video Length Confirmation** | Interactive prompts for duration, aspect ratio, style |
| **📋 Skill Health Check** | Run `python check_skill.py --all` for complete system validation |

## Contents

### Available Motion Graphics Styles

| Style | Family | Best For | Demo Duration |
|-------|--------|----------|---------------|
| `creator-motion-graphics` | Kinetic Type | Business creators, high-energy content | 21.5s |
| `warm-canvas` | Talking Head | Editorial content, calm explanations | 32.6s |
| `chalk-talk` | Hand-Drawn | Explaining ideas, educational | 20.8s |
| `clean-tech` | Kinetic Type | Technical topics, UI cards | 20.0s |
| `software-walkthrough` | Screen and UI | Tutorials, app demos | 19.5s |
| `data-story` | Data | Numbers, trends, charts | 21.0s |
| `pop-info` | Illustrated | Infographics, fun content | 12.0s |

### Folder Structure

```
skill/
├── README.md                    # This file
├── SFX-MAPPING.md               # Sound effects mapping guide
├── STYLES.md                    # Style selection guide
├── styles/                        # All 7 motion graphics styles
│   ├── creator-motion-graphics/
│   ├── warm-canvas/
│   ├── chalk-talk/
│   ├── clean-tech/
│   ├── software-walkthrough/
│   ├── data-story/
│   └── pop-info/
├── fonts/                         # All font resources
│   ├── ttf/                       # TrueType font files
│   ├── web/                       # Web fonts (.woff2)
│   └── fonts.css                  # CSS font declarations
├── references/
│   ├── story-guide.md           # How to write story.js
│   └── example-story-warm-canvas.js  # Complete working example
├── engine/
│   ├── player.js                # Video editor player
│   ├── page.html                # HTML page template
│   └── hidpi.js                 # High-DPI support
├── server/                        # Local preview server
│   ├── index.html               # Dashboard
│   ├── video-player.js          # Client-side player with audio
│   ├── style.css                # Styles
│   └── index.js                 # Client logic
├── SFX/                           # Pre-recorded sound effects
│   ├── Camera Shutters/
│   ├── Clicks/
│   ├── Data Collect/
│   ├── Gear/
│   ├── Money/
│   ├── Pop/
│   ├── Risers/
│   ├── Ui Sound Effects/
│   └── Whooshes/
├── cli.py                         # Quick CLI integration
├── server.py                      # Local video server
├── auto-video-editor.py           # Full automated pipeline
└── check_skill.py                 # Skill validation tool
```

## Quick Start

### 1. Choose a Style

Read `STYLES.md` to quickly select the best style for your topic.

### 2. Generate Video from Topic (Auto Mode)

```bash
# Basic generation with SFX
python auto-video-editor.py --topic "How to grow your email list" --duration 30

# With strong scroll-stopping hook
python auto-video-editor.py --topic "Email marketing secrets" --duration 35 --hook

# With full skill check after generation
python auto-video-editor.py --topic "Productivity tips" --duration 45 --check

# All options combined
python auto-video-editor.py --topic "AI automation" --duration 60 --hook --check --aspect 16:9
```

### 3. Interactive Mode

```bash
python auto-video-editor.py --interactive
```

This will ask:
1. Input type (script or video)
2. Topic/keyword
3. Target duration
4. Aspect ratio (16:9, 9:16, 1:1)
5. Category (explainer, motion-graphics, hybrid)
6. Style preference
7. **Strong hook** (optional - stops scrolling!)
8. Run skill check after?

### 4. CLI Integration (For AI Coding Environments)

```bash
# Generate from topic with full audio
python cli.py --topic "Your topic here" --duration 30 --hook

# Get the integration template
python cli.py --template

# Quick setup
python cli.py --setup ./my-video-project
```

### 5. Local Preview Server (With Audio!)

```bash
# Start server
python server.py --port 8080

# Open in browser
# http://localhost:8080

# Controls:
# Space = Play/Pause
# M = Mute/Unmute audio
# Click SFX buttons = Test sounds
```

### 6. Skill Health Check

```bash
# Full system check
python check_skill.py --all

# Specific checks
python check_skill.py --sfx    # Sound effects only
python check_skill.py --fonts  # Fonts only
python check_skill.py --styles # Styles only

# Save report
python check_skill.py --all --report check-report.json
```

## Understanding the Structure

Each style in `styles/<style-name>/` contains:
- `style.json` - Configuration (fonts, description)
- `style.md` - Detailed style guide with rules
- `base.js` - The motion graphics engine with:
  - SFX (synthesized sound kit)
  - Color palette `C`
  - Helper functions
  - Demo scene functions
  - Timeline (`TL`) and cuts (`CUTS`) definitions

### Write Your Story

Create a `story.js` file following the patterns in:
- `references/story-guide.md` - The contract
- `references/example-story-warm-canvas.js` - Complete example

The story.js must export:
```javascript
var EDIT = {
  D: <duration_in_seconds>,           // Video length
  SPANS: [[start, end], ...],         // Graphics active periods
  draw(ctx, t) { /* frame-drawing code */ },
  score(k) { /* sound effects */ }
};
```

## Fonts Used

The bundled font stylesheet provides 14 families: Anton, Archivo, Cabin Sketch, DM Mono, DM Sans, Fraunces, Fredoka, IBM Plex Mono, Instrument Serif, Inter, Inter Tight, JetBrains Mono, Kalam, and Noto Sans Devanagari. The additional font names transcribed from the supplied image are optional suggestions, not included font files; see references/font-catalog.md.

| Style | Primary Font | Secondary Font | Accent |
|-------|-------------|----------------|--------|
| Creator Motion Graphics | Anton (caps) | Instrument Serif (italic) | Inter (labels) |
| Warm Canvas | Fraunces (serif) | Inter (UI) | - |
| Chalk Talk | Cabin Sketch | Kalam | Inter captions |
| Clean Tech | Inter Tight | DM Sans | JetBrains Mono |
| Software Walkthrough | DM Sans | DM Mono | - |
| Data Story | Archivo | IBM Plex Mono | - |
| Pop Info | Fredoka | - | - |

Use multiple complementary font families in each video, choosing about 2-3 to fit the scenes. Keep captions and recurring text on a consistent, readable face, with 1-2 families per scene. Use decorative fonts only for short accents, and check availability before rendering. See references/font-catalog.md for the full list and usage guidance.

## Sound Effects

All styles use synthesized sound effects (defined in `base.js`). The SFX kit includes:

**Text/Title Effects:**
- `slam` - Main text impact (with low thump)
- `boom` - Big moment/CTA

**UI/Cards:**
- `pop` - Card/chip appearance
- `tick` - Counter update

**Transitions:**
- `whoosh` - Scene transition (left:1, right:-1)

**Highlights:**
- `marker` - Highlighter swipe
- `sparkle` - Small highlight

**Special Effects:**
- `riser` - Buildup tension
- `glitch` - Digital glitch

**Music & Ambience:**
- `music` - Background music track
- `drone` - Ambient drone

**All Options:**
- `gain` - Volume 0.0-1.0
- `pan` - Stereo position -1.0 to 1.0
- `dur` - Duration in seconds
- `soft` - Voiceover mode (55% volume)

See `SFX-MAPPING.md` for pre-recorded audio file equivalents.

## Example: Strong Hook Story.js

```javascript
var EDIT = {
  D: 35,
  SPANS: [[0.1, 3.1], [3.1, 34.9]],

  draw(ctx, t) {
    // Strong hook - stops scrolling!
    if (t < 3.1) {
      const progress = (t - 0.1) / 3.0;
      ctx.globalAlpha = progress;
      ctx.font = '120px "Anton", sans-serif';
      ctx.fillStyle = '#ff3b30';
      ctx.strokeStyle = '#ffd60a';
      ctx.lineWidth = 8;
      ctx.textAlign = 'center';
      ctx.strokeText('WHY EMAIL MARKETING IS CHANGING EVERYTHING', 640, 360);
      ctx.fillStyle = '#f4f1ea';
      ctx.fillText('WHY EMAIL MARKETING IS CHANGING EVERYTHING', 640, 360);

      if (progress > 0.3) {
        ctx.fillStyle = '#28c740';
        ctx.font = '40px "Inter", sans-serif';
        ctx.fillText('STOP SCROLLING', 640, 500);
      }
    } else {
      ctx.fillStyle = '#f4f1ea';
      ctx.font = '60px "Anton", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText('Email Marketing Secrets', 640, 360);
    }
  },

  score(k) {
    k.music(0.5, 33, { bpm: 98, gain: 0.6 });
    k.play('slam', 0.1, { gain: 1.0 });
    k.play('boom', 0.9, { gain: 1.2 });
    // ... more SFX
    k.drone(2, 33, { gain: 0.3 });
  }
};
```

## Skill Check Output Example

```
✅ SKILL IS READY FOR USE
📊 SUMMARY
  ✅ Passed: 47
  ⚠️  Warnings: 1
  ❌ Errors: 0
  📈 Pass Rate: 97.9%
```

## Integration

This skill is designed to work with:
- Python (for transcription and rendering scripts)
- ffmpeg (video processing)
- Whisper (transcription)
- Headless Chromium (frame rendering)
- **Local web server for real-time preview with audio**

## Command Reference

### auto-video-editor.py
```
--topic <string>         Video topic/keyword (triggers research)
--duration <int>         Target duration in seconds
--aspect <ratio>         Aspect ratio: 16:9, 9:16, 1:1
--category <type>        explainer, motion-graphics, hybrid
--style <name>           Override style selection
--hook                   Add strong scroll-stopping hook
--check                  Run skill check after generation
--interactive            Interactive question flow
```

### cli.py
```
--topic <string>         Generate video from topic
--duration <int>         Duration in seconds (default: 30)
--hook                   Enable strong hook
--template               Show integration template
--setup <dir>            Create project structure
--style                  List available styles
--sfx                    List sound effects
--font                   List available fonts
```

### server.py
```
--port <int>             Server port (default: 8080)
--topic <string>         Video topic for display
--duration <int>         Duration for display
--style <name>           Style for display
```

### check_skill.py
```
--all                    Run all checks
--sfx                    Check SFX files
--fonts                  Check fonts
--styles                 Check styles
--server                 Check server files
--report <file>          Save JSON report
```

---

**Built for creators who want professional motion graphics with full audio integration.**

## Professional topic-to-video work

The full question flow remains in INSTRUCTION.txt. For topic videos, follow PRODUCTION-QUALITY.md: research and verify claims, use relevant real images/official logos with rights checks and source notes, keep motion purposeful and typography restrained, and audition local SFX. k.play() is synthesized audio and does not play the recordings in SFX/; use a mixer/renderer that supports audio-file clips to include them. Deliver only files actually produced.
