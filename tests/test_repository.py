"""Structural validation only; does not evaluate agent behavior."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"kiss", "kiss-design", "kiss-review", "kiss-audit", "kiss-debt"}


class RepositoryTests(unittest.TestCase):
    def test_skill_layout_and_metadata(self):
        dirs = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        self.assertEqual(dirs, SKILLS)
        for name in sorted(SKILLS):
            with self.subTest(skill=name):
                content = (ROOT / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(content.startswith("---\n"))
                _, metadata, body = content.split("---", 2)
                self.assertIn(f"name: {name}\n", metadata)
                self.assertRegex(metadata, r"(?m)^description: .+")
                self.assertTrue(body.strip())

    def test_local_document_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(path=path, target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_scenario_catalog(self):
        scenarios = json.loads((ROOT / "benchmarks/scenarios.json").read_text())
        self.assertGreaterEqual(len(scenarios), 10)
        self.assertEqual(len({s["id"] for s in scenarios}), len(scenarios))
        for scenario in scenarios:
            self.assertTrue(scenario["task"])
            self.assertTrue(scenario["checks"])

    def test_no_inherited_runtime_or_publishing(self):
        for name in ("hooks", "package.json", "pi-extension",
                     ".github/workflows/publish.yml", ".claude-plugin",
                     ".codex-plugin"):
            self.assertFalse((ROOT / name).exists(), name)

    def test_upstream_attribution(self):
        self.assertIn("Copyright (c) 2026 DietrichGebert",
                      (ROOT / "LICENSE").read_text())
        self.assertIn("DietrichGebert/ponytail", (ROOT / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
