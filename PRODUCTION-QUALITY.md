# Professional Video Production Standard

Use this guide alongside the existing question flow and selected style. Keep the current input → duration/style/tone → build → render flow. Do not replace the style engine or helpers.

## Research and story
- For a topic-only request, research the subject on the live web before writing. Prefer primary sources, reputable organizations, original studies, and official product pages. Check dates and corroborate important claims.
- Never present example data, guessed statistics, or placeholder results in helper scripts as researched facts. If a claim cannot be confirmed, remove or qualify it.
- Build a concise story with a strong opening, a few useful beats, clear transitions, and a satisfying ending. Keep the length and pacing appropriate. Preserve the audio policy: no generated narration by default for topic/script videos; use narration only if requested or supplied.
- Make a beat sheet recording each message, visual, start/end time, transition, and sound cue. Use one shared TL/CUTS/SPANS timeline for picture and audio.

## Real visuals, images, and logos
- Use real, topic-specific photographs, product screenshots, diagrams, maps, and official logos when they improve understanding or credibility. Prefer official sources for product marks/screenshots and reputable stock or public-domain/appropriately licensed media for photos.
- Check relevance, freshness, authenticity, and usage rights. Do not scrape search thumbnails, remove watermarks, invent logos, or imply endorsement. Avoid logos that add no information.
- Save chosen assets beside the project so the edit remains portable. Preserve aspect ratio; crop with intent; avoid stretching; use consistent grading, framing, and restrained parallax/camera movement.
- Keep assets-sources.md with each asset description, direct source page, creator/rights or license information when available, and scene/time used. Cite researched claims and disclose meaningful uncertainty in a short source note.

## Motion and typography
- Preserve the selected style's visual language, palette, composition, and helpers. Every movement should explain, direct attention, or support a transition.
- Use smooth easing, consistent timing, clean masks/reveals, restrained depth, stable camera moves, and motivated transitions. Avoid abrupt jumps, random effects, excessive bounce/shake/glitch, clutter, and motion that harms readability.
- Use about two or three complementary font families across the whole video, and no more than two in a scene. Keep captions/body/UI text in one consistent, highly legible family. Use one display family for headlines and, if useful, one restrained accent face for short emphasis. Maintain hierarchy, contrast, spacing, safe margins, and phone-size readability. Prefer bundled fonts; check availability and licensing before any other family.
- Keep colors, logo proportions, stroke widths, corner radii, shadows, and icon treatment consistent.

## Sound effects from SFX/
- Inspect and audition local SFX files. Choose a small, polished set suitable for the topic and selected style. For interface/title/data moments, audition premium UI candidates such as SFX/Ui Sound Effects/UI Premium Open.wav, Ui Digital Click.wav, Ui Enter.wav, and SFX/Pop/Premium And Smooth Pop.wav. Choose by listening, not filename alone.
- Attach each sound to the exact visual event on the shared timeline. A click lands as the control responds; a card sound lands when its entrance settles; a whoosh spans a transition; a riser resolves at the reveal. Trim and align the transient, use small fades and sensible gain/pan, avoid clipping and unrelated cues, keep at most two prominent effects at once, and leave quiet space. Duck effects/music under supplied speech.
- Important: k.play(...) in style demos creates procedural audio; it does not load files from SFX/. To use bundled recordings, place them on a timeline with an editor/renderer that supports audio-file clips, or mix a synchronized SFX stem into the final video. Do not claim the recordings were used unless they are audible in the final mix. If no available tool can mix local samples, state that and use the strongest supported alternative.
- Preserve the selected style's sound character. Use premium UI sounds for events that are actually interface-like; do not add cues the selected style explicitly rules out.

## Render and delivery
- Render the complete requested video, not only a script, when the environment can do so. Keep story.js, used assets, source notes, and final video in a clearly named project folder.
- Review the result; fix timing, clipping, spelling, unsupported claims, poor crops, and audio synchronization before delivery.
- Only report deliverables that exist. Be specific about anything the tools could not render or mix.

## Existing helper scripts

Before relying on a documented command, confirm the referenced script and capability are present in this copy of the folder. Some older examples refer to scripts such as scripts/render.py or report automatic SFX integration, while this folder's actual workflow scripts may be scaffolds or may only create procedural audio. Do not claim a command ran or a capability exists until you verify it. Use the available renderer and editor tools to complete the requested video where possible.
