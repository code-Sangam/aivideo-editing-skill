# 🎯 Quick Paste - AI Video Editor Skill

## 📋 PASTE THIS INTO ANY AI CODING ENVIRONMENT:

````markdown
I have a motion graphics skill folder. Please help me create a professional video from my content.

**Question 1**: What's your input? (Answer A, B, or C)
- A) Raw video file
- B) Video script text
- C) Audio file

**Question 2**: What type of video? (Answer A, B, or C)
- A) Explainer video (speaker + clean graphics)
- B) Motion graphics (full animation)
- C) Hybrid (both)

**Question 3**: What's the topic/keyword?

**Question 4**: Target duration in seconds?

**Question 5**: Any specific tone? (professional/energetic/calm)
````

## 🎨 Style Quick Reference

| Style | Use For | Duration |
|-------|---------|----------|
| creator-motion-graphics | Business, punchy | 21.5s |
| warm-canvas | Explainer, talking head | 32.6s |
| chalk-talk | Education | 20.8s |
| clean-tech | Tech, UI | 20.0s |
| software-walkthrough | Tutorials | 19.5s |
| data-story | Data, charts | 21.0s |
| pop-info | Fun, casual | 12.0s |

## 🎵 SFX Quick Reference

| Sound | Use Case |
|-------|----------|
| slam | Word landing |
| pop | Card appears |
| whoosh | Scene transition |
| boom | Big moment |
| marker | Highlight |
| tick | Counter |
| click | UI button |
| riser | Build tension |
| strike | Wrong idea |

## 🚀 Render Command

```bash
python "SKILL/scripts/render.py" . --style [STYLE] --preset slow
```

## 📁 Skill Folder Contents

```
skill/
├── README.md           # This file
├── INSTRUCTION.txt     # Full instructions for AI
├── QUICK-PASTE.md      # This quick reference
├── STYLES.md           # Style selection guide
├── SFX-MAPPING.md      # Sound effects mapping
├── skill.json          # Configuration
├── cli.py              # CLI helper
├── workflows/
│   └── auto-video-editor.py  # Pipeline script
├── styles/             # 7 motion graphics styles
├── fonts/              # 14 bundled font families; optional suggestions in references/font-catalog.md
├── SFX/                # 76 sound effects
├── engine/             # Video player/renderer
└── references/         # Guides and examples
```

## 🎯 Ready to Use!

Just paste the **INSTRUCTION.txt** content into any AI (Claude, ChatGPT, etc.) and they'll have everything they need to create professional motion graphics videos.

Use multiple complementary font families in each video, choosing about 2-3 to match the scenes. Keep captions readable and consistent, and use decorative fonts sparingly for short accents. Names in the image-based catalog are suggestions; their font files are not bundled.

## 🎬 Professional Finish

Keep the existing question flow. For topic videos, research and verify claims using reliable current sources. Use real relevant photos and official logos when useful, check rights, and save source/scene notes in assets-sources.md. Preserve the selected style; use smooth purposeful motion, readable captions, and about 2–3 complementary font families per video (max 2 in a scene, captions consistent).

Audition suitable premium sounds in SFX/ and align each to its visual event. The style k.play() calls synthesize audio and do not play those files; use a renderer/mixer that supports recorded audio clips, and do not claim they are mixed if not. See PRODUCTION-QUALITY.md and INSTRUCTION.txt.
