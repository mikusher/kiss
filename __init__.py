"""Hermes adapter: register bundled skills without hooks or background state."""
from pathlib import Path


def register(ctx):
    """Expose the canonical skill files to Hermes."""
    root = Path(__file__).resolve().parent / "skills"
    for path in sorted(root.glob("*/SKILL.md")):
        ctx.register_skill(path.parent.name, path)
