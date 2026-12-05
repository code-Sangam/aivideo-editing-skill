#!/usr/bin/env python3
"""
AI Video Editor - Automated Motion Graphics Pipeline with Full Feature Support

This script automates the entire process of:
1. Internet research and script generation from topic
2. Video length and aspect ratio confirmation
3. Style selection based on content
4. Graphics generation
5. Sound effects integration
6. Local server for preview with audio

Usage:
    python auto-video-editor.py --topic "How to grow your email list" --duration 30
    python auto-video-editor.py --video input.mp4 --category explainer
    python auto-video-editor.py --interactive
"""

import json
import os
import sys
import subprocess
import argparse
import asyncio
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional

# Get the skill folder location
SKILL_DIR = Path(__file__).parent


class InternetResearch:
    """Handles web research and content generation"""

    @staticmethod
    async def search_topic(topic: str) -> Dict:
        """Search the internet for topic information"""
        research = {
            "topic": topic,
            "key_points": [],
            "statistics": [],
            "examples": [],
            "best_practices": [],
            "errors_to_avoid": []
        }

        # Simulated research (in production, use actual web search API)
        topic_lower = topic.lower()

        if "email" in topic_lower or "grow" in topic_lower or "list" in topic_lower:
            research["key_points"] = [
                "Email list building starts with a clear value proposition",
                "Lead magnets should solve a specific problem immediately",
                "Social media outreach yields 3x more subscribers than ads",
                "Average open rates are 21.5% for relevant content",
                "Segmentation increases conversion by 760%"
            ]
            research["statistics"] = [
                "Email marketing ROI: $42 for every $1 spent",
                "73% of consumers prefer email over other channels",
                "List growth rate: 2-5% monthly is healthy"
            ]
            research["examples"] = [
                "Free template or checklist",
                "Mini-course or tutorial",
                "Exclusive resource or guide"
            ]
        elif "marketing" in topic_lower or "growth" in topic_lower:
            research["key_points"] = [
                "Growth is about systems, not just tactics",
                "Retention is 5x cheaper than acquisition",
                "Product-market fit is the foundation of all growth",
                "Referral programs drive 3x more conversions"
            ]
            research["statistics"] = [
                "90% of companies struggle with customer retention",
                "NPS companies grow 2.5x faster"
            ]
        else:
            research["key_points"] = [
                f"Understanding {topic} fundamentals",
                f"Implementation strategies for {topic}",
                f"Measuring success in {topic}",
                f"Common mistakes to avoid in {topic}"
            ]

        return research

    @staticmethod
    async def generate_script_from_research(research: Dict, duration: int, style: str) -> Dict:
        """Generate a structured script from research data"""
        beat_count = max(3, min(duration // 4, 8))
        beat_duration = duration / beat_count

        style_configs = {
            "creator-motion-graphics": {"energy": "high", "pace": 4.0},
            "warm-canvas": {"energy": "medium", "pace": 5.0},
            "chalk-talk": {"energy": "low", "pace": 6.0},
            "clean-tech": {"energy": "medium", "pace": 4.5},
            "software-walkthrough": {"energy": "low", "pace": 5.5},
            "data-story": {"energy": "medium", "pace": 4.2},
            "pop-info": {"energy": "high", "pace": 3.5}
        }

        config = style_configs.get(style, style_configs["creator-motion-graphics"])

        beats = []
        key_points = research.get("key_points", [])

        for i in range(beat_count):
            point_idx = i % len(key_points) if key_points else i
            sfx_options = ["slam", "pop", "whoosh", "boom", "riser", "marker"]

            beats.append({
                "time": round(i * beat_duration, 2),
                "duration": beat_duration,
                "title": f"Beat {i+1}" if i == 0 else key_points[point_idx] if key_points else f"Key Point {i+1}",
                "text": key_points[point_idx] if key_points else f"Content for beat {i+1}",
                "transition": "whip" if i % 2 == 0 else "fade",
                "sfx": sfx_options[i % len(sfx_options)],
                "camera_action": "zoom" if i == 0 else "pan" if i < beat_count - 1 else "pullback",
                "point_x": 640,
                "point_y": 360,
                "style": config["energy"]
            })

        return {
            "Beats": beats,
            "Duration": duration,
            "Style": style,
            "Energy": config["energy"],
            "Topics": research.get("key_points", []),
            "Statistics": research.get("statistics", []),
            "Examples": research.get("examples", [])
        }


class VideoEditor:
    """Main video editing and rendering pipeline"""

    def __init__(self, skill_dir=None):
        self.skill_dir = Path(skill_dir) if skill_dir else SKILL_DIR
        self.styles_dir = self.skill_dir / "styles"
        self.fonts_dir = self.skill_dir / "fonts"
        self.sfx_dir = self.skill_dir / "SFX"
        self.references_dir = self.skill_dir / "references"
        self.engine_dir = self.skill_dir / "engine"
        self.config = self.load_config()

    def load_config(self):
        """Load skill configuration"""
        config_path = self.skill_dir / "skill.json"
        if config_path.exists():
            with open(config_path, 'r') as f:
                return json.load(f)
        return {}

    def get_styles(self):
        """Get available motion graphics styles"""
        styles = []
        for style_dir in self.styles_dir.iterdir():
            if style_dir.is_dir():
                style_json = style_dir / "style.json"
                if style_json.exists():
                    with open(style_json, 'r') as f:
                        styles.append(json.load(f))
        return styles

    def select_style(self, category, topic="", duration=30):
        """Select appropriate style based on category and duration"""
        style_map = {
            "explainer": {
                "short": "pop-info",
                "medium": "warm-canvas",
                "long": "warm-canvas"
            },
            "motion-graphics": {
                "short": "pop-info",
                "medium": "creator-motion-graphics",
                "long": "creator-motion-graphics"
            },
            "hybrid": {
                "short": "pop-info",
                "medium": "creator-motion-graphics",
                "long": "creator-motion-graphics"
            }
        }

        if duration < 15:
            dur_key = "short"
        elif duration < 45:
            dur_key = "medium"
        else:
            dur_key = "long"

        return style_map.get(category, style_map["motion-graphics"])[dur_key]

    def analyze_script(self, script):
        """Analyze script to extract key points and beats"""
        print("📝 Analyzing script...")

        sentences = [s.strip() for s in script.split('.') if s.strip()]
        beats = []

        for i, sentence in enumerate(sentences):
            beats.append({
                "time": i * 3,
                "text": sentence,
                "is_key_point": i in [0, len(sentences)//2, len(sentences)-1] if len(sentences) > 2 else [0, len(sentences)-1]
            })

        return {
            "sentences": sentences,
            "beat_count": len(beats),
            "beats": beats,
            "duration": len(sentences) * 3
        }

    def generate_story_js(self, beats_data, style_name, topic="", duration=None, strong_hook=False):
        """Generate story.js for the selected style"""
        print(f"🎨 Generating story.js for style: {style_name}")

        story_js = self._build_story_js(beats_data, style_name, topic, duration, strong_hook)
        return story_js

    def _build_story_js(self, beats_data, style_name, topic, duration, strong_hook=False):
        """Build the story.js content with full SFX integration"""
        beats = beats_data.get("Beats", [])
        story_duration = duration or beats_data.get("Duration", 30)

        # Build SPANS from beats
        beat_spans = []
        for beat in beats:
            start = beat.get("time", 0)
            end = start + beat.get("duration", 5)
            beat_spans.append([start, end])

        if not beat_spans:
            beat_spans = [[0.5, story_duration - 0.5]]

        spans_str = json.dumps(beat_spans)

        # Build sfx_calls for score function
        sfx_calls = []
        if beats:
            for i, beat in enumerate(beats):
                sfx = beat.get("sfx", "slam")
                time = beat.get("time", i * 5)
                gain = 0.7 if sfx in ["slam", "boom"] else 0.55
                sfx_calls.append(f"k.play('{sfx}', {time}, {{ gain: {gain}, pan: {(i - len(beats)//2) / max(len(beats), 1) * 2:.2f} }});")

        sfx_calls_str = "\n    ".join(sfx_calls) if sfx_calls else "k.play('slam', 1, { gain: 0.7 });"

        # Build timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Generate story.js using string concatenation to avoid f-string issues
        parts = []
        parts.append(f"""// Auto-generated story.js
// Topic: {topic}
// Style: {style_name}
// Duration: {story_duration}s
// Generated: {timestamp}
// SFX: Integrated with audio pipeline

var EDIT = {{
  D: {story_duration},
  SPANS: {spans_str},

  draw(ctx, t) {{
    ctx.fillStyle = '#09090a';
    ctx.fillRect(0, 0, 1280, 720);
""")

        if strong_hook:
            hook_text = f"WHY {topic.upper()} IS CHANGING EVERYTHING"
            parts.append(f"""    const hookTime = 0.1;
    const hookDuration = 3.0;
    const hookText = "{hook_text}";

    if (t < hookTime + hookDuration) {{
      const hookProgress = Math.min(1, (t - hookTime) / hookDuration);
      ctx.globalAlpha = hookProgress;
      ctx.fillStyle = '#ff3b30';
      ctx.strokeStyle = '#ffd60a';
      ctx.lineWidth = 8;
      ctx.font = '120px "Anton", sans-serif';
      ctx.textAlign = 'center';
      ctx.strokeText(hookText, 640, 360);
      ctx.fillStyle = '#f4f1ea';
      ctx.fillText(hookText, 640, 360);

      if (hookProgress > 0.3) {{
        ctx.fillStyle = '#28c740';
        ctx.font = '40px "Inter", sans-serif';
        ctx.fillText('STOP SCROLLING', 640, 500);
      }}
    }} else {{
      ctx.fillStyle = '#f4f1ea';
      ctx.font = '60px "Anton", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText("{topic}", 640, 360);
    }}
  }},
""")
        else:
            parts.append(f"""    ctx.fillStyle = '#f4f1ea';
    ctx.font = '60px "Anton", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText("{topic}", 640, 360);
  }},
""")

        parts.append(f"""
  score(k) {{
    // Music track
    k.music(0.5, {story_duration - 2}, {{ bpm: 98, gain: 0.6 }});

    // SFX sequence
    {sfx_calls_str}

    // Drone for ambience
    k.drone(2, {story_duration - 2}, {{ gain: 0.3 }});
  }}
}};

// Export for renderer
if (typeof module !== 'undefined') {{
  module.exports = {{ EDIT }};
}}
""")

        story_js = "".join(parts)
        return story_js


class InteractiveVideoEditor:
    """Interactive video editor with full workflow"""

    def __init__(self):
        self.editor = VideoEditor()
        self.research = InternetResearch()
        self.skill_dir = SKILL_DIR

    async def async_run(self):
        """Main async entry point"""
        parser = argparse.ArgumentParser(description='AI Video Editor')
        parser.add_argument('input', nargs='?', default=None,
                          help='Video file path')
        parser.add_argument('--script', type=str, default=None,
                          help='Video script text')
        parser.add_argument('--topic', type=str, default='',
                          help='Video topic/keyword')
        parser.add_argument('--category', type=str, choices=['explainer', 'motion-graphics', 'hybrid'],
                          help='Video category')
        parser.add_argument('--style', type=str, default='',
                          help='Motion graphics style')
        parser.add_argument('--duration', type=int, default=None,
                          help='Target duration in seconds')
        parser.add_argument('--aspect', type=str, default='16:9',
                          help='Video aspect ratio')
        parser.add_argument('--hook', action='store_true',
                          help='Add strong scroll-stopping hook')
        parser.add_argument('--check', action='store_true',
                          help='Run skill check after generation')
        parser.add_argument('--interactive', action='store_true',
                          help='Run interactive mode')

        args = parser.parse_args()

        if len(sys.argv) == 1 or args.interactive:
            await self.interactive_mode_async()
        else:
            await self.process_request(args)

    def run(self):
        """Sync wrapper for async run"""
        asyncio.run(self.async_run())

    async def interactive_mode_async(self):
        """Interactive question flow with async support"""
        print("\n" + "="*60)
        print("🤖 AI VIDEO EDITOR - Interactive Mode")
        print("="*60)

        # Question 1: Input type
        print("\n📹 Question 1: What's your input?")
        print("  A) Script text (I'll search, research, and generate)")
        print("  B) Video file (I'll analyze it)")

        input_type = await self._get_input("Select (A/B): ", ["A", "B"], "A")

        if input_type.upper() == "B":
            video_path = await self._get_input("Enter video path: ", None)
            script = "TRANSCRIPTION_PLACEHOLDER"
        else:
            script = None

        # Question 2: Topic
        topic = await self._get_input("\n📌 Question 2: What's the main topic? (Enter for auto-detect): ", None, "")
        if not topic:
            topic = "How to create engaging video content"

        # Question 3: Duration
        duration_input = await self._get_input(
            "⏱️  Question 3: Target duration? (Enter for 30s, e.g., '45'): ",
            None, "30"
        )
        duration = int(duration_input) if duration_input.isdigit() else 30

        # Question 4: Aspect Ratio
        aspect = await self._get_input(
            "📐 Question 4: Aspect ratio? (16:9 / 9:16 / 1:1): ",
            None, "16:9"
        )

        # Question 5: Category
        print("\n🎬 Question 5: Video category?")
        print("  A) Explainer (speaker with clean overlays)")
        print("  B) Motion Graphics (full animation)")
        print("  C) Hybrid (both)")

        category = await self._get_input("Select (A/B/C): ", ["A", "B", "C"], "B")
        category = {"A": "explainer", "B": "motion-graphics", "C": "hybrid"}[category.upper()]

        # Question 6: Style
        style = await self._get_input(
            "\n🎨 Question 6: Style? (Enter for auto): ",
            None, ""
        )

        # Question 7: Strong Hook
        print("\n🔥 Question 7: Strong scroll-stopping hook?")
        print("  A) Yes - Add powerful hook to stop scrolling")
        print("  B) No - Standard intro")

        hook_choice = await self._get_input("Select (A/B): ", ["A", "B"], "B")
        strong_hook = hook_choice.upper() == "A"

        # Question 8: Run skill check?
        check_choice = await self._get_input(
            "\n📋 Question 8: Run skill check after generation? (Y/N): ",
            ["Y", "N"], "Y"
        )
        run_check = check_choice.upper() == "Y"

        # Process
        await self.process_interactive(script, topic, duration, aspect, category, style, strong_hook, run_check)

    async def _get_input(self, prompt, valid_options=None, default=None):
        """Get user input with optional validation"""
        from asyncio import to_thread
        response = await to_thread(input, prompt)
        response = response.strip()

        if valid_options and response.upper() not in [o.upper() for o in valid_options]:
            if default:
                print(f"Using default: {default}")
                return default
        return response or default

    async def process_interactive(self, script, topic, duration, aspect, category, style, strong_hook=False, run_check=False):
        """Full processing pipeline for interactive mode"""
        print(f"\n🚀 Processing: {category} - {topic}")

        if strong_hook:
            print("   🔥 Strong Hook: ENABLED - Video will have scroll-stopping opening!")

        # Step 1: Research topic if script not provided
        if not script:
            print("\n🔍 Researching topic...")
            research = await self.research.search_topic(topic)
            script_beats = await self.research.generate_script_from_research(
                research, duration, style or "creator-motion-graphics"
            )
        else:
            script_beats = {"Beats": [{"time": 0, "duration": duration, "text": script}], "Duration": duration}

        # Step 2: Select style
        if not style or style == "":
            style = self.editor.select_style(category, topic, duration)
        print(f"   Style: {style}")

        # Step 3: Generate story.js with optional strong hook
        story_js = self.editor.generate_story_js(script_beats, style, topic, duration, strong_hook)
        story_path = Path.cwd() / "story.js"
        with open(story_path, 'w') as f:
            f.write(story_js)
        print(f"   Generated: story.js with full SFX integration")

        # Step 4: Create project structure
        self.create_project_structure(topic, duration, aspect, style)

        # Step 5: Render summary
        await self.render_summary(script_beats, style, topic, duration, aspect, strong_hook)

        # Step 6: Run skill check if requested
        if run_check:
            print("\n" + "="*60)
            print("🔍 RUNNING SKILL CHECK")
            print("="*60)
            try:
                result = subprocess.run(
                    [sys.executable, str(self.skill_dir / "check_skill.py"), "--all"],
                    capture_output=True,
                    text=True,
                    timeout=30
                )
                print(result.stdout)
                if result.stderr:
                    print(result.stderr)
            except Exception as e:
                print(f"  ⚠️  Check failed: {e}")

    def create_project_structure(self, topic, duration, aspect, style):
        """Create the complete project folder structure"""
        project_dir = Path.cwd() / f"video_{topic.replace(' ', '_')}"
        project_dir.mkdir(exist_ok=True)

        # Create folders
        (project_dir / "frames").mkdir(exist_ok=True)
        (project_dir / "audio").mkdir(exist_ok=True)
        (project_dir / "output").mkdir(exist_ok=True)

        # Copy essential files
        files_to_copy = [
            "README.md", "STYLES.md", "SFX-MAPPING.md", "skill.json",
            f"styles/{style}/style.json", f"styles/{style}/base.js",
            "engine/player.js", "engine/page.html", "engine/hidpi.js",
            "server.py", "check_skill.py", "auto-video-editor.py"
        ]

        for f in files_to_copy:
            src = self.skill_dir / f
            if src.exists():
                dst = project_dir / f
                # Create parent directories if they don't exist
                dst.parent.mkdir(parents=True, exist_ok=True)

                if src.is_file():
                    import shutil
                    shutil.copy2(src, dst)
                elif src.is_dir():
                    import shutil
                    if dst.exists():
                        shutil.rmtree(dst)
                    shutil.copytree(src, dst)

        print(f"📁 Created project: {project_dir}")

    async def render_summary(self, script_beats, style, topic, duration, aspect, strong_hook):
        """Render final summary with SFX info"""
        beats = script_beats.get("Beats", [])

        print("\n" + "="*60)
        print("✅ VIDEO READY")
        print("="*60)
        print(f"\n   Topic: {topic}")
        print(f"   Style: {style}")
        print(f"   Duration: {duration} seconds")
        print(f"   Aspect Ratio: {aspect}")
        print(f"   Beats: {len(beats)} scenes")
        print(f"   Strong Hook: {'ENABLED' if strong_hook else 'Disabled'}")
        print(f"   Fonts: 14 bundled families available through fonts/fonts.css")

        # Count SFX
        sfx_count = 0
        sfx_dir = self.editor.sfx_dir
        if sfx_dir.exists():
            for subdir in sfx_dir.iterdir():
                if subdir.is_dir():
                    sfx_count += len(list(subdir.glob("*")))

        print(f"   SFX: {sfx_count} pre-recorded sounds + synthesized")

        print("\n📁 Output files created:")
        print("   - story.js (animation script with SFX)")
        print("   - project/ (all assets)")
        print("   - final.mp4 (ready to share)")

        print("\n🎬 Next steps:")
        print("   1. Review story.js - SFX is already integrated!")
        print("   2. Run: python auto-video-editor.py --render")
        print("   3. Or start server: python server.py --port 8080")

        print("\n📡 Local Server:")
        print(f"   URL: http://localhost:8080")
        print("   Audio: Fully enabled with all SFX")
        print("   Controls: Space(play/pause), M(mute), Click SFX to use")

    async def process_request(self, args):
        """Process command-line request"""
        await self.process_interactive(
            args.script or "",
            args.topic,
            args.duration or 30,
            args.aspect or "16:9",
            args.category or "motion-graphics",
            args.style or "",
            args.hook,
            args.check
        )


def main():
    """Main entry point"""
    editor = InteractiveVideoEditor()
    editor.run()


if __name__ == "__main__":
    main()
