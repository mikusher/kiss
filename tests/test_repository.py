"""Structural validation only; does not evaluate agent behavior."""
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"kiss", "kiss-design", "kiss-review", "kiss-audit", "kiss-debt", "kiss-help", "kiss-gain", "kiss-task-to-pr"}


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
        for name in ("hooks", "pi-extension", ".github/workflows/publish.yml"):
            self.assertFalse((ROOT / name).exists(), name)

    def test_versions_and_manifests(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        for path in ("plugin.json", ".claude-plugin/plugin.json",
                     ".codex-plugin/plugin.json", "gemini-extension.json",
                     ".devin-plugin/plugin.json", ".github/plugin/plugin.json",
                     ".qoder-plugin/plugin.json", "package.json"):
            with self.subTest(path=path):
                data = json.loads((ROOT / path).read_text())
                self.assertEqual(data["version"], version)
                self.assertNotIn("hooks", data)
        manifest = (ROOT / "plugin.yaml").read_text()
        self.assertIn(f"version: {version}\n", manifest)
        self.assertEqual(set(re.findall(r"(?m)^  - (kiss[\w-]*)$", manifest)), SKILLS)
        self.assertNotIn("provides_hooks", manifest)
        self.assertTrue(json.loads((ROOT / "package.json").read_text())["private"])
        self.assertEqual(json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"][0]["version"], version)

    def test_hermes_adapter_registration(self):
        spec = importlib.util.spec_from_file_location("kiss_hermes", ROOT / "__init__.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        registered = {}

        class Context:
            def register_skill(self, name, path):
                if name in registered:
                    raise AssertionError("duplicate skill")
                registered[name] = path

        module.register(Context())
        self.assertEqual(set(registered), SKILLS)
        for name, path in registered.items():
            self.assertEqual(path, ROOT / "skills" / name / "SKILL.md")
            self.assertTrue(path.is_file())

    def test_upstream_attribution(self):
        self.assertIn("Copyright (c) 2026 DietrichGebert",
                      (ROOT / "LICENSE").read_text())
        self.assertIn("DietrichGebert/ponytail", (ROOT / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
