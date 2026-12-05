#!/usr/bin/env python3
"""
Skill Check/Validator Script
Complete system check for the AI Video Editor skill

Usage:
    python check_skill.py [--all] [--sfx] [--fonts] [--styles] [--server]
"""

import json
import sys
import os
import hashlib
import argparse
from pathlib import Path
from datetime import datetime

# Skill folder location
SKILL_ROOT = Path(__file__).parent


class SkillChecker:
    """Complete skill validation and integrity check"""

    def __init__(self):
        self.skill_dir = SKILL_ROOT
        self.results = {
            "passed": 0,
            "warnings": 0,
            "errors": 0,
            "checks": []
        }

    def log(self, category, status, message, details=None):
        """Log a check result"""
        result = {
            "category": category,
            "status": status,
            "message": message,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.results["checks"].append(result)

        if status == "PASS":
            self.results["passed"] += 1
            print(f"  ✅ {message}")
        elif status == "WARN":
            self.results["warnings"] += 1
            print(f"  ⚠️  {message}")
        else:
            self.results["errors"] += 1
            print(f"  ❌ {message}")

        if details:
            print(f"     {details}")

    def check_sfx_files(self):
        """Check SFX folder integrity and files"""
        print("\n🎵 SOUND EFFECTS CHECK")
        print("=" * 50)

        sfx_dir = self.skill_dir / "SFX"

        if not sfx_dir.exists():
            self.log("SFX", "ERROR", "SFX folder not found")
            return

        expected_categories = [
            "Clicks", "Whooshes", "Pop", "Risers",
            "Money", "Gear", "Data Collect", "Ui Sound Effects"
        ]

        total_files = 0
        for category in expected_categories:
            cat_dir = sfx_dir / category
            if cat_dir.exists():
                files = list(cat_dir.glob("*.*"))
                count = len(files)
                total_files += count
                status = "PASS" if count > 0 else "WARN"
                self.log("SFX", status, f"{category}: {count} files")
            else:
                self.log("SFX", "WARN", f"{category}: folder missing")

        self.log("SFX", "PASS", f"Total SFX files: {total_files}")

        # Check for audio formats
        audio_extensions = ['.wav', '.mp3', '.wma', '.ogg']
        audio_files = []
        for ext in audio_extensions:
            audio_files.extend(sfx_dir.rglob(f"*{ext}"))

        if audio_files:
            self.log("SFX", "PASS", f"Audio files found: {len(audio_files)}")
        else:
            self.log("SFX", "WARN", "No audio files found - SFX may not play")

    def check_fonts(self):
        """Check font files availability"""
        print("\n🔤 FONTS CHECK")
        print("=" * 50)

        fonts_dir = self.skill_dir / "fonts"

        if not fonts_dir.exists():
            self.log("Fonts", "WARN", "Fonts folder not found")
            return

        # Check for TTF fonts
        ttf_files = list(fonts_dir.rglob("*.ttf"))
        woff_files = list(fonts_dir.rglob("*.woff"))
        woff2_files = list(fonts_dir.rglob("*.woff2"))

        self.log("Fonts", "PASS", f"TTF fonts: {len(ttf_files)}")
        self.log("Fonts", "PASS", f"WOFF fonts: {len(woff_files)}")
        self.log("Fonts", "PASS", f"WOFF2 fonts: {len(woff2_files)}")

        # Check for fonts.css
        css_file = fonts_dir / "fonts.css"
        if css_file.exists():
            self.log("Fonts", "PASS", "fonts.css present")
        else:
            self.log("Fonts", "WARN", "fonts.css missing")

    def check_styles(self):
        """Check style configurations"""
        print("\n🎨 STYLES CHECK")
        print("=" * 50)

        styles_dir = self.skill_dir / "styles"

        if not styles_dir.exists():
            self.log("Styles", "ERROR", "Styles folder not found")
            return

        expected_styles = [
            "creator-motion-graphics",
            "warm-canvas",
            "chalk-talk",
            "clean-tech",
            "software-walkthrough",
            "data-story",
            "pop-info"
        ]

        style_count = 0
        for style in expected_styles:
            style_path = styles_dir / style
            if style_path.exists():
                # Check for required files
                style_json = style_path / "style.json"
                base_js = style_path / "base.js"

                has_json = style_json.exists()
                has_base = base_js.exists()

                if has_json and has_base:
                    style_count += 1
                    self.log("Styles", "PASS", f"{style}: complete")
                elif has_json:
                    self.log("Styles", "WARN", f"{style}: missing base.js")
                elif has_base:
                    self.log("Styles", "WARN", f"{style}: missing style.json")
                else:
                    self.log("Styles", "ERROR", f"{style}: missing files")
            else:
                self.log("Styles", "ERROR", f"{style}: folder missing")

        self.log("Styles", "PASS", f"Total complete styles: {style_count}")

        # Check skill.json
        skill_json = self.skill_dir / "skill.json"
        if skill_json.exists():
            try:
                with open(skill_json, 'r') as f:
                    config = json.load(f)
                self.log("Styles", "PASS", "skill.json valid")

                # Check for SFX types
                if "sfxTypes" in config:
                    self.log("Styles", "PASS", f"SFX types defined: {len(config['sfxTypes'])}")
                if "sfxCategories" in config:
                    self.log("Styles", "PASS", f"SFX categories: {len(config['sfxCategories'])}")
            except json.JSONDecodeError:
                self.log("Styles", "ERROR", "skill.json invalid JSON")
        else:
            self.log("Styles", "ERROR", "skill.json missing")

    def check_engine(self):
        """Check rendering engine files"""
        print("\n⚙️  ENGINE CHECK")
        print("=" * 50)

        engine_dir = self.skill_dir / "engine"

        if not engine_dir.exists():
            self.log("Engine", "ERROR", "Engine folder not found")
            return

        required_files = ["player.js", "page.html", "hidpi.js"]

        for f in required_files:
            file_path = engine_dir / f
            if file_path.exists():
                size = file_path.stat().st_size
                self.log("Engine", "PASS", f"{f}: {size} bytes")
            else:
                self.log("Engine", "ERROR", f"{f}: missing")

    def check_scripts(self):
        """Check Python scripts"""
        print("\n🐍 SCRIPTS CHECK")
        print("=" * 50)

        scripts = ["cli.py", "server.py", "auto-video-editor.py"]

        for script in scripts:
            script_path = self.skill_dir / script
            if script_path.exists():
                size = script_path.stat().st_size
                # Check if executable
                is_exec = os.access(script_path, os.X_OK)
                self.log("Scripts", "PASS", f"{script}: {size} bytes{' (executable)' if is_exec else ''}")
            else:
                # Check in workflows folder
                work_script = self.skill_dir / "workflows" / script
                if work_script.exists():
                    self.log("Scripts", "PASS", f"{script}: in workflows folder")
                else:
                    self.log("Scripts", "ERROR", f"{script}: missing")

    def check_references(self):
        """Check reference documentation"""
        print("\n📚 REFERENCES CHECK")
        print("=" * 50)

        ref_dir = self.skill_dir / "references"

        if not ref_dir.exists():
            self.log("References", "WARN", "References folder missing")
            return

        expected_refs = ["story-guide.md", "example-story-warm-canvas.js"]

        for ref in expected_refs:
            ref_path = ref_dir / ref
            if ref_path.exists():
                self.log("References", "PASS", f"{ref}: present")
            else:
                self.log("References", "WARN", f"{ref}: missing")

        # Check for more references
        other_refs = list(ref_dir.glob("*.md")) + list(ref_dir.glob("*.js"))
        if other_refs:
            self.log("References", "PASS", f"Additional docs: {len(other_refs)} files")

    def check_sfx_mapping(self):
        """Check SFX mapping documentation"""
        print("\n📋 SFX MAPPING CHECK")
        print("=" * 50)

        mapping_file = self.skill_dir / "SFX-MAPPING.md"

        if mapping_file.exists():
            size = mapping_file.stat().st_size
            self.log("SFX", "PASS", f"SFX-MAPPING.md: {size} bytes")

            # Check content
            with open(mapping_file, 'r') as f:
                content = f.read().lower()

            if 'slam' in content and 'pop' in content and 'whoosh' in content:
                self.log("SFX", "PASS", "All core SFX documented")
            else:
                self.log("SFX", "WARN", "Some SFX types may be missing documentation")
        else:
            self.log("SFX", "ERROR", "SFX-MAPPING.md missing")

    def check_audio_integration(self):
        """Check that audio is properly integrated in rendering"""
        print("\n🔊 AUDIO INTEGRATION CHECK")
        print("=" * 50)

        player_js = self.skill_dir / "engine" / "player.js"

        if player_js.exists():
            with open(player_js, 'r') as f:
                content = f.read()

            # Check for audio-related functions
            audio_checks = [
                ("SFX.render", "SFX render function"),
                ("__renderSfx", "SFX rendering hook"),
                ("__sfxChunk", "SFX chunk extraction"),
                ("scoreSound", "Score function"),
                ("AudioContext", "Web Audio API")
            ]

            for check_name, description in audio_checks:
                if check_name.lower() in content.lower():
                    self.log("Audio", "PASS", f"{description} found")
                else:
                    self.log("Audio", "WARN", f"{description} not found")

        server_py = self.skill_dir / "server.py"
        if server_py.exists():
            with open(server_py, 'r') as f:
                content = f.read()

            if "audio" in content.lower() or "sfx" in content.lower():
                self.log("Audio", "PASS", "Server supports audio")
            else:
                self.log("Audio", "WARN", "Server may not handle audio")

    def check_readme(self):
        """Check README documentation"""
        print("\n📖 README CHECK")
        print("=" * 50)

        readme = self.skill_dir / "README.md"

        if readme.exists():
            size = readme.stat().st_size
            self.log("Docs", "PASS", f"README.md: {size} bytes")

            with open(readme, 'r') as f:
                content = f.read().lower()

            # Check for key sections
            required_sections = ["sfx", "sound", "audio", "style", "font"]
            for section in required_sections:
                if section in content:
                    self.log("Docs", "PASS", f"Documented: {section}")
                else:
                    self.log("Docs", "WARN", f"May need {section} documentation")
        else:
            self.log("Docs", "ERROR", "README.md missing")

    def run_full_check(self):
        """Run all checks"""
        print("\n" + "=" * 60)
        print("🔍 AI VIDEO EDITOR SKILL - FULL CHECK")
        print("=" * 60)
        print(f"Location: {self.skill_dir}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # Run all checks
        self.check_readme()
        self.check_styles()
        self.check_fonts()
        self.check_sfx_files()
        self.check_sfx_mapping()
        self.check_engine()
        self.check_scripts()
        self.check_references()
        self.check_audio_integration()

        # Summary
        print("\n" + "=" * 60)
        print("📊 SUMMARY")
        print("=" * 60)
        print(f"  ✅ Passed: {self.results['passed']}")
        print(f"  ⚠️  Warnings: {self.results['warnings']}")
        print(f"  ❌ Errors: {self.results['errors']}")

        total = self.results['passed'] + self.results['warnings'] + self.results['errors']
        if total > 0:
            pass_rate = (self.results['passed'] / total) * 100
            print(f"  📈 Pass Rate: {pass_rate:.1f}%")

        # Final status
        if self.results['errors'] == 0:
            print("\n✅ SKILL IS READY FOR USE")
            if self.results['warnings'] > 0:
                print("⚠️  Some warnings may need attention")
            return True
        else:
            print(f"\n❌ SKILL NEEDS ATTENTION ({self.results['errors']} errors)")
            return False

    def generate_report(self, output_file=None):
        """Generate a JSON report of the check results"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "skill_path": str(self.skill_dir),
            "totals": {
                "passed": self.results['passed'],
                "warnings": self.results['warnings'],
                "errors": self.results['errors'],
                "total_checks": len(self.results['checks'])
            },
            "status": "READY" if self.results['errors'] == 0 else "NEEDS_ATTENTION",
            "checks": self.results['checks']
        }

        if output_file:
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2)
            print(f"\nReport saved to: {output_file}")
        else:
            print("\n" + json.dumps(report, indent=2))

        return report


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='AI Video Editor Skill Check')
    parser.add_argument('--all', action='store_true', help='Run full check')
    parser.add_argument('--sfx', action='store_true', help='Check SFX only')
    parser.add_argument('--fonts', action='store_true', help='Check fonts only')
    parser.add_argument('--styles', action='store_true', help='Check styles only')
    parser.add_argument('--server', action='store_true', help='Check server only')
    parser.add_argument('--report', type=str, help='Output JSON report')

    args = parser.parse_args()

    checker = SkillChecker()

    if args.sfx:
        checker.check_sfx_files()
        checker.check_sfx_mapping()
        checker.check_audio_integration()
    elif args.fonts:
        checker.check_fonts()
    elif args.styles:
        checker.check_styles()
    elif args.server:
        checker.check_engine()
        checker.check_scripts()
    else:
        # Full check
        all_passed = checker.run_full_check()
        if args.report:
            checker.generate_report(args.report)

        sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()