"""Contract tests; not an installation in a real Hermes host."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("kiss_hermes", ROOT / "__init__.py")
plugin = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plugin)


class Context:
    def __init__(self):
        self.skills = {}
        self.commands = {}
        self.hooks = {}

    def register_skill(self, name, path):
        self.skills[name] = path

    def register_command(self, name, handler, **kwargs):
        self.commands[name] = handler

    def register_hook(self, name, handler):
        self.hooks[name] = handler


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.ctx = Context()
        plugin.register(self.ctx)
        self.command = self.ctx.commands["kiss"]
        self.context = self.ctx.hooks["pre_llm_call"]

    def test_registration(self):
        self.assertEqual(len(self.ctx.skills), 8)
        self.assertEqual(set(self.ctx.hooks), {"pre_llm_call", "on_session_finalize"})

    def test_default_and_activation(self):
        self.assertEqual(self.context("a"), {"context": plugin.OFF})
        self.assertIn("balanced", self.command("", session_id="a"))
        self.assertIn("KISS mode: balanced", self.context("a")["context"])
        self.assertIn("Invariants", self.context("a")["context"])

    def test_modes_isolated_and_off_supersedes(self):
        self.command("strict", session_id="a")
        self.command("light", session_id="b")
        self.assertIn("strict", self.context("a")["context"])
        self.assertIn("light", self.context("b")["context"])
        self.command("off", session_id="a")
        self.assertEqual(self.context("a"), {"context": plugin.OFF})
        self.assertIn("light", self.context("b")["context"])

    def test_invalid_or_missing_session_does_not_change_state(self):
        self.command("strict", session_id="a")
        self.assertIn("Usage:", self.command("unknown", session_id="a"))
        self.assertIn("No active session", self.command("light"))
        self.assertIsNone(self.context())
        self.assertIn("strict", self.context("a")["context"])

    def test_finalize_and_restart(self):
        self.command("strict", session_id="a")
        self.ctx.hooks["on_session_finalize"](session_id="a")
        self.assertEqual(self.context("a"), {"context": plugin.OFF})
        self.command("light", session_id="b")
        restarted = Context()
        plugin.register(restarted)
        self.assertEqual(restarted.hooks["pre_llm_call"]("b"), {"context": plugin.OFF})


if __name__ == "__main__":
    unittest.main()
