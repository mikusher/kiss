"""Local command-hook contract tests, not real agent smoke tests."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "hooks" / "session_mode.py"


class SessionHookTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.data = Path(self.temp.name)

    def invoke(self, kind, prompt=None, session="a", host="claude", source=None, data=True):
        env = os.environ.copy()
        env.pop("CLAUDE_PLUGIN_DATA", None)
        env.pop("PLUGIN_DATA", None)
        if data:
            env["CLAUDE_PLUGIN_DATA" if host == "claude" else "PLUGIN_DATA"] = str(self.data)
        event = {"hook_event_name": kind, "session_id": session, "prompt": prompt, "source": source}
        result = subprocess.run([sys.executable, str(HOOK), host], input=json.dumps(event),
                                capture_output=True, text=True, encoding="utf-8", env=env, check=True, timeout=5)
        return json.loads(result.stdout)

    def context(self, *args, **kwargs):
        return self.invoke(*args, **kwargs)["hookSpecificOutput"]["additionalContext"]

    def test_default_off_and_no_state(self):
        self.assertIn("mode is off", self.context("SessionStart"))
        self.assertEqual(self.invoke("UserPromptSubmit", "Implement feature"), {})
        self.assertEqual(list(self.data.iterdir()), [])

    def test_activation_and_compaction(self):
        self.assertIn("mode: balanced", self.context("UserPromptSubmit", "kiss mode"))
        self.assertIn("Invariants", self.context("UserPromptSubmit", "kiss mode strict"))
        self.assertIn("mode: strict", self.context("SessionStart", source="compact"))
        self.assertIn("mode: strict", self.context("UserPromptSubmit", "Fix bug"))
        body = (ROOT / "skills/kiss/SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
        for host in ("claude", "codex"):
            self.invoke("UserPromptSubmit", "kiss mode balanced", host=host)
            self.assertEqual(self.context("UserPromptSubmit", "Review change", host=host).split("\n\n", 1)[1], body)

    def test_exact_command_and_invalid_mode(self):
        self.invoke("UserPromptSubmit", "kiss mode light")
        for text in ("Review the string kiss mode off", "kiss mode strict please", "/kiss unknown"):
            self.assertIn("mode: light", self.context("UserPromptSubmit", text))
        self.assertIn("mode is off", self.context("UserPromptSubmit", "/kiss off"))
        self.assertEqual(self.invoke("UserPromptSubmit", "Fix bug"), {})

    def test_session_and_host_isolation(self):
        self.invoke("UserPromptSubmit", "kiss mode strict", session="../unsafe")
        self.assertEqual(self.invoke("UserPromptSubmit", "Fix bug", session="other"), {})
        self.assertEqual(self.invoke("UserPromptSubmit", "Fix bug", session="../unsafe", host="codex"), {})
        self.assertEqual(len(list(self.data.rglob("*.txt"))), 1)
        self.assertIn("mode: strict", self.context("UserPromptSubmit", "Fix bug", session="../unsafe"))

    def test_cleanup_and_clear(self):
        self.invoke("UserPromptSubmit", "kiss mode strict")
        self.assertEqual(self.invoke("SessionEnd"), {})
        self.assertEqual(list(self.data.rglob("*.txt")), [])
        self.invoke("UserPromptSubmit", "kiss mode light")
        self.assertIn("mode is off", self.context("SessionStart", source="clear"))
        self.assertEqual(list(self.data.rglob("*.txt")), [])

    def test_missing_data_or_session_and_unsupported_event(self):
        self.assertEqual(self.invoke("UserPromptSubmit", "kiss mode strict", data=False), {})
        self.assertEqual(self.invoke("UserPromptSubmit", "kiss mode strict", session=""), {})
        self.assertEqual(self.invoke("PreToolUse", "kiss mode strict"), {})
        self.assertEqual(list(self.data.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
