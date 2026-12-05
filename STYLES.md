# Style Selection Guide

Quick reference for choosing the right motion graphics style for your content.

## At a Glance

| Style | When to Use | Visual Feel | Color Palette | Text Size |
|-------|-------------|-------------|---------------|-----------|
| **Creator Motion Graphics** | Business, high-energy, punchy content | Bold kinetic typography, dark background | Near-black, yellow accents, green for growth, red for wrong | 80px+ for statements |
| **Warm Canvas** | Calm explanations, editorial, talking head | Serif captions, picture-in-picture canvas | Warm off-white, soft pastels | 56px serif, 30px Inter |
| **Chalk Talk** | Educational, explaining concepts | Hand-drawn chalk on dark board | White chalk on black | 60px Cabin Sketch |
| **Clean Tech** | Technical, UI-focused, professional | Crisp cards, kinetic type | Light, clean, dark UI elements | Large Inter, JetBrains Mono |
| **Software Walkthrough** | Tutorials, app demos, screen recordings | Mock app screens, cursor, clicks | Light backgrounds, dark UI | 30px DM Sans |
| **Data Story** | Data, numbers, charts, trends | Dark charts, rolling counters | Dark background, bright data colors | 80px Archivo for numbers |
| **Pop Info** | Fun infographics, casual content | Flat illustrated scenes | Bright, playful colors | 20px Fredoka |

## Decision Flow

### 1. Is the speaker the star?
- **Yes** → Consider **Warm Canvas** (talking head friendly) or **Chalk Talk**
- **No** → Use full-screen styles (**Creator Motion Graphics**, **Clean Tech**, **Data Story**, etc.)

### 2. What's the content tone?
- **High-energy, punchy** → Creator Motion Graphics
- **Calm, editorial** → Warm Canvas
- **Educational, friendly** → Chalk Talk
- **Professional, technical** → Clean Tech or Software Walkthrough
- **Data-heavy** → Data Story
- **Fun, casual** → Pop Info

### 3. What visual elements are needed?
| Element | Best Styles |
|---------|-------------|
| Number counters | Data Story, Creator Motion Graphics |
| Screen mockups | Software Walkthrough |
| Chalk drawings | Chalk Talk |
| Dark thematic | Creator Motion Graphics, Data Story |
| Light clean | Clean Tech, Software Walkthrough |
| Illustrated characters | Pop Info |
| Serif captions | Warm Canvas |

## Style-Specific Notes

### Creator Motion Graphics
- Feature: Kinetic type, punch zooms, highlighters, stamping
- Good for: "How to" videos, business tips, growth stories
- Key colors: Yellow (#ffd60a), green (#3dff8f), red (#ff3b30)

### Warm Canvas
- Feature: Picture-in-picture speaker, chapter cards, clean overlays
- Good for: Explainer videos, thoughtful content, personal narratives
- Key colors: Sky blue, warm off-white, pastel tints

### Chalk Talk
- Feature: Hand-drawn chalk effects, chalkboard background
- Good for: Teaching, explaining complex ideas, educational content
- Key behavior: Chalk scribble animations, arrow draws

### Clean Tech
- Feature: Crisp UI cards, code blocks, dark mode aesthetic
- Good for: Tech tutorials, software demos, product demos
- Key elements: JetBrains Mono for code, Inter Tight for UI

### Software Walkthrough
- Feature: Mock app screens, cursor movements, click animations
- Good for: Software tutorials, app demos, UI walkthroughs
- Key element: Browser mockup layer, cursor arrow helper

### Data Story
- Feature: Chart building, counters, data visualizations
- Good for: Business reports, data analysis, trend stories
- Key animations: Counter roll-up, chart reveal

### Pop Info
- Feature: Flat illustrated scenes, character art, infographic layouts
- Good for: Casual content, social media, fun facts
- Note: Shortest demo duration (12s), great for quick beats

## Font Reference

The style families below are bundled in the local font stylesheet:

| Style | Fonts (in order of use) |
|-------|------------------------|
| Creator Motion Graphics | Anton (statements), Instrument Serif italic (emotional), Inter (supporting) |
| Warm Canvas | Fraunces (serif headlines), Inter (captions, UI) |
| Chalk Talk | Cabin Sketch (body), Kalam (handwritten), Inter (captions) |
| Clean Tech | Inter Tight (primary), JetBrains Mono (code) |
| Software Walkthrough | DM Sans (UI), DM Mono (code) |
| Data Story | Archivo (headlines), IBM Plex Mono (data) |
| Pop Info | Fredoka (all text) |

### Scene-aware typography

Use multiple complementary font families in each video, choosing about 2-3 to match the scenes' subjects or moods. Keep captions, body copy, and recurring labels consistent, with 1-2 families per scene. Use ornate or novelty faces only for short titles or emphasis. The optional names from the supplied image are in references/font-catalog.md. They are not bundled font files, so confirm availability and use a bundled family as fallback.

## Sound Effects Reference

| Sound Name | Use Case |
|------------|----------|
| `slam` | Words landing, key statements |
| `pop` | Cards, chips, bullets appearing |
| `tick` | Counter updates |
| `click` | UI interactions |
| `whoosh` | Scene cuts, transitions |
| `riser` | Building tension |
| `glitch` | Digital cuts, errors |
| `marker` | Highlighters, key words |
| `strike` | Wrong ideas, corrections |
| `stamp` | Rejections |
| `keys` | Typing |
| `send` | Message sending |
| `boom` | Big number locks, impacts |
| `shimmer` | Special moments |
| `sparkle` | Highlights |

## Quick Start Code Template

```javascript
// In your story.js

// Style imports - get from your style's base.js
const { C, F, CUTS, SCENES, TL, ... } = require('./base.js');

// Define your timeline
var TL = {
  D: 30, // 30 seconds total
  // Your timing markers...
};

// Define your scene functions
function sceneHook(c, t) { /* ... */ }
function sceneMain(c, t) { /* ... */ }

// Build the scenes array
var SCENES = [sceneHook, sceneMain];

// The EDIT object
var EDIT = {
  D: TL.D,
  SPANS: [[0.5, 5.0], [6.0, 12.0]], // When graphics play
  
  draw(ctx, t) {
    // Draw each frame based on time t (0 to D)
    // Use helper functions from base.js
  },
  
  score(k) {
    // Play sound effects at specific times
    // k.play('slam', 1.0, { gain: 0.8 });
  }
};

// Export for the system
window.EDIT = EDIT;
```
