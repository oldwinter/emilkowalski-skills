#!/usr/bin/env python3
"""Lock README Reference to a job → skill map plus companion files."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SKILLS = ROOT / "skills"

SKILL_NAMES = (
    "animate",
    "animate-expo",
    "animation-performance",
    "animation-vocabulary",
    "apple-design",
    "ask-emil",
    "ask-sonner",
    "break-ui",
    "choreograph",
    "emil-design-eng",
    "find-animation-opportunities",
    "fix-layout-shift",
    "gestures",
    "improve-animations",
    "interrupt-ui",
    "learn-taste",
    "mobile-native",
    "pick-ui-library",
    "prototype",
    "remove-animations",
    "review-animations",
    "write-swift",
)

COMPANIONS = (
    "skills/animate/RECIPES.md",
    "skills/animate-expo/RECIPES.md",
    "skills/choreograph/RECIPES.md",
    "skills/review-animations/STANDARDS.md",
    "skills/improve-animations/AUDIT.md",
    "skills/improve-animations/PLAN-TEMPLATE.md",
    "skills/prototype/PICKER.md",
    "skills/ask-sonner/API.md",
    "skills/break-ui/CATALOG.md",
    "skills/fix-layout-shift/CATALOG.md",
    "skills/emil-design-eng/COMPONENTS.md",
    "skills/emil-design-eng/PERFORMANCE.md",
)

EXCLUSIVE_JOBS = (
    ("Write one web animation", "animate", "Review a diff"),
    ("Write one React Native / Expo animation", "animate-expo", "web CSS"),
    ("Make a web app feel native on phones", "mobile-native", "React Native"),
    ("Stress-test a UI with worst-case data", "break-ui", "Redesign"),
    ("Review a motion diff", "review-animations", "Write features"),
    ("Audit every animation and write plans", "improve-animations", "Apply the fixes"),
    ("Find places that should (or must not) move", "find-animation-opportunities", "Implement"),
)


def reference_section(text: str) -> str:
    match = re.search(r"^## Reference\n(.*)\Z", text, flags=re.M | re.S)
    if not match:
        raise AssertionError("missing ## Reference")
    return match.group(1)


def table_rows(section: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(r":?-{3,}:?", cells[0]):
            continue
        rows.append(cells)
    return rows


class ReadmeSkillMapTests(unittest.TestCase):
    def test_reference_lists_every_skill_with_local_entry(self) -> None:
        section = reference_section(README.read_text(encoding="utf-8"))
        for name in SKILL_NAMES:
            self.assertIn(f"](./skills/{name}/SKILL.md)", section, name)
        for phrase in (
            "fix-layout-shift",
            "interrupt-ui",
            "learn-taste",
            "ask-emil",
        ):
            self.assertIn(phrase, section)

    def test_grouped_catalog_links_skills_and_companions(self) -> None:
        readme = README.read_text(encoding="utf-8")
        section = reference_section(readme)
        for name in SKILL_NAMES:
            rel = f"skills/{name}/SKILL.md"
            self.assertIn(f"](./{rel})", section, name)
            self.assertTrue((ROOT / rel).is_file(), rel)
        for rel in COMPANIONS:
            self.assertIn(f"](./{rel})", section, rel)
            self.assertTrue((ROOT / rel).is_file(), rel)
        self.assertIn("npx skills add oldwinter/emilkowalski-skills --full-depth", readme)
        self.assertIn("当前 22 个 skill", readme)
        self.assertIn(
            "npx skills@latest add oldwinter/emilkowalski-skills --full-depth",
            readme,
        )
        self.assertNotIn("npx skills@latest add emilkowalski/skills", readme)
        self.assertIn("skills/animate/SKILL.md)** — Builds an animation from scratch", readme)


if __name__ == "__main__":
    unittest.main()
