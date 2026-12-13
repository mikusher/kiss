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
                content = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(content.startswith("---\n"))
                _, metadata, body = content.split("---", 2)
                self.assertIn(f"name: {name}\n", metadata)
                self.assertRegex(metadata, r"(?m)^description: .+")
                self.assertTrue(body.strip())

    def test_local_document_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(path=path, target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_scenario_catalog(self):
        scenarios = json.loads((ROOT / "benchmarks/scenarios.json").read_text(encoding="utf-8"))
        import sys
        sys.path.insert(0, str(ROOT / "benchmarks"))
        from fixtures import TASKS
        self.assertEqual(len(scenarios), 10)
        self.assertEqual(set(TASKS), {s["id"] for s in scenarios})
        for scenario in scenarios:
            task = TASKS[scenario["id"]]
            self.assertFalse(set(task["checks"]) & set(task.get("review", {})))
            self.assertEqual(set(scenario["checks"]), set(task["checks"]) | set(task.get("review", {})))
        self.assertEqual(len({s["id"] for s in scenarios}), len(scenarios))
        for scenario in scenarios:
            self.assertTrue(scenario["task"])
            self.assertTrue(scenario["checks"])

    def test_no_inherited_runtime_or_publishing(self):
        for name in ("pi-extension", ".github/workflows/publish.yml"):
            self.assertFalse((ROOT / name).exists(), name)

    def test_versions_and_manifests(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        for path in ("plugin.json", ".claude-plugin/plugin.json",
                     ".codex-plugin/plugin.json", "gemini-extension.json",
                     ".devin-plugin/plugin.json", ".github/plugin/plugin.json",
                     ".qoder-plugin/plugin.json", "package.json"):
            with self.subTest(path=path):
                data = json.loads((ROOT / path).read_text(encoding="utf-8"))
                self.assertEqual(data["version"], version)
                if path in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
                    name = "claude" if path.startswith(".claude") else "codex"
                    self.assertEqual(data["hooks"], f"./hooks/{name}.json")
                    hooks = json.loads((ROOT / "hooks" / f"{name}.json").read_text(encoding="utf-8"))["hooks"]
                    self.assertEqual(set(hooks), {"SessionStart", "UserPromptSubmit", "SessionEnd"})
                    for groups in hooks.values():
                        self.assertEqual(len(groups), 1)
                        self.assertEqual(len(groups[0]["hooks"]), 1)
                        self.assertEqual(groups[0]["hooks"][0]["type"], "command")
                    self.assertTrue((ROOT / "hooks/session_mode.py").is_file())
                else:
                    self.assertNotIn("hooks", data)
        manifest = (ROOT / "plugin.yaml").read_text(encoding="utf-8")
        self.assertIn(f"version: {version}\n", manifest)
        self.assertEqual(set(re.findall(r"(?m)^  - (kiss[\w-]*)$", manifest)), SKILLS)
        hooks = manifest.split("provides_hooks:\n", 1)[1].split("provides_commands:", 1)[0]
        self.assertEqual(set(re.findall(r"(?m)^  - (\w+)$", hooks)), {"pre_llm_call", "on_session_finalize"})
        commands = manifest.split("provides_commands:\n", 1)[1].split("provides_skills:", 1)[0]
        self.assertEqual(set(re.findall(r"(?m)^  - (kiss[\w-]*)$", commands)), SKILLS)
        self.assertNotIn("provides_tools", manifest)
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
                     ".github/plugin/marketplace.json"):
            with self.subTest(path=path):
                data = json.loads((ROOT / path).read_text(encoding="utf-8"))
                self.assertEqual(data["plugins"][0]["name"], "kiss")
        self.assertEqual(json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))["contextFileName"], "KISS.md")
        self.assertEqual(json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["pi"]["skills"], ["./skills"])
        self.assertTrue(json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["private"])
        self.assertEqual(json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]["version"], version)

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

            def register_hook(self, name, callback):
                pass

            def register_command(self, name, handler, **kwargs):
                pass

        module.register(Context())
        self.assertEqual(set(registered), SKILLS)
        for name, path in registered.items():
            self.assertEqual(path, ROOT / "skills" / name / "SKILL.md")
            self.assertTrue(path.is_file())

    def test_upstream_attribution(self):
        self.assertIn("Copyright (c) 2026 DietrichGebert",
                      (ROOT / "LICENSE").read_text(encoding="utf-8"))
        self.assertIn("DietrichGebert/ponytail", (ROOT / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
