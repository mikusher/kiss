"""Verify the data-only distribution contract."""
import hashlib
import importlib.util
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_portable", ROOT / "scripts/build_portable.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PortableTests(unittest.TestCase):
    def test_exact_payload_and_deterministic_checksum(self):
        with TemporaryDirectory() as tmp:
            first = module.build(ROOT, Path(tmp) / "one")
            second = module.build(ROOT, Path(tmp) / "two")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            expected = {"LICENSE", "VERSION", "KISS.md", "INSTALL.md"}
            expected |= {f"skills/{p.name}/SKILL.md" for p in (ROOT / "skills").iterdir() if p.is_dir()}
            with ZipFile(first) as pack:
                self.assertEqual(set(pack.namelist()), expected)
                self.assertEqual(len(pack.namelist()), len(expected))
                for name in expected - {"INSTALL.md"}:
                    self.assertEqual(pack.read(name), (ROOT / name).read_text(encoding="utf-8").encode())
                self.assertEqual(pack.read("INSTALL.md"), (ROOT / "docs/portable-install.md").read_text(encoding="utf-8").encode())
            digest = hashlib.sha256(first.read_bytes()).hexdigest()
            self.assertEqual(first.with_suffix(".zip.sha256").read_text().strip(), f"{digest}  {first.name}")
            with self.assertRaises(FileExistsError):
                module.build(ROOT, first.parent)
