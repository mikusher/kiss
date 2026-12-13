"""Build a deterministic, data-only portable skills archive from a reviewed checkout."""
import argparse
import hashlib
import re
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("kiss", "kiss-audit", "kiss-debt", "kiss-design", "kiss-gain",
          "kiss-help", "kiss-review", "kiss-task-to-pr")


def build(root, output):
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Invalid release version")
    sources = {f"skills/{name}/SKILL.md": f"skills/{name}/SKILL.md" for name in SKILLS}
    sources.update({"LICENSE": "LICENSE", "VERSION": "VERSION",
                    "KISS.md": "KISS.md", "INSTALL.md": "docs/portable-install.md"})
    payload = {}
    for dest, source in sources.items():
        path = root / source
        if any(p.is_symlink() for p in (path, *path.parents) if p != root and root in p.parents):
            raise ValueError(f"Symlink not allowed: {source}")
        # Normalize checkout line endings for byte-identical Windows/Unix builds.
        payload[dest] = path.read_text(encoding="utf-8").encode("utf-8")
    output.mkdir(parents=True, exist_ok=False)
    archive = output / f"kiss-skills-v{version}.zip"
    with ZipFile(archive, "x", compression=ZIP_STORED) as pack:
        for name, data in sorted(payload.items()):
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            pack.writestr(entry, data)
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(
        f"{checksum}  {archive.name}\n", encoding="ascii", newline="\n")
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New output directory")
    args = parser.parse_args()
    print(build(ROOT, args.output))
