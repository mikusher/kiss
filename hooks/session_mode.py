"""Opt-in advisory session mode for Claude Code and Codex command hooks."""
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = {"off", "light", "balanced", "strict"}
EVENTS = {"SessionStart", "UserPromptSubmit", "SessionEnd"}
OFF = "KISS mode is off. Earlier optional KISS mode guidance no longer applies. Explicit skill requests and normal requirements still apply."
COMMAND = re.compile(r"(?:kiss mode|/kiss)(?:[ \t]+(off|light|balanced|strict))?", re.IGNORECASE)


def state_path(data_dir, host, session_id):
    # The host, not the prompt or workspace, supplies the storage root.
    digest = hashlib.sha256(session_id.encode("utf-8")).hexdigest()
    return data_dir / "kiss-modes" / host / (digest + ".txt")


def read_mode(path):
    try:
        mode = path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return "off"
    return mode if mode in MODES else "off"


def write_mode(path, mode):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Replace atomically so concurrent readers never see partial content.
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".kiss-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as file:
            file.write(mode + "\n")
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def handle(event, data_dir, host):
    kind = event.get("hook_event_name")
    session_id = event.get("session_id")
    if kind not in EVENTS or not isinstance(session_id, str) or not session_id or len(session_id) > 1024:
        return {}
    path = state_path(data_dir, host, session_id)
    if kind == "SessionEnd":
        path.unlink(missing_ok=True)
        return {}
    mode = read_mode(path)
    changed = False
    if kind == "SessionStart" and event.get("source") == "clear":
        path.unlink(missing_ok=True)
        mode = "off"
    elif kind == "UserPromptSubmit":
        prompt = event.get("prompt")
        match = COMMAND.fullmatch(prompt.strip()) if isinstance(prompt, str) else None
        if match:
            requested = match.group(1)
            mode = requested.lower() if requested else ("balanced" if mode == "off" else mode)
            write_mode(path, mode)
            changed = True
    if mode == "off":
        # Supersede earlier optional context on explicit off or session replay.
        if not changed and kind != "SessionStart":
            return {}
        context = OFF
    else:
        body = (ROOT / "skills" / "kiss" / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
        context = f"KISS mode: {mode}. Apply this mode instead of previous optional modes.\n\n{body}"
    if changed:
        context += "\nThe user requested only a mode change; acknowledge it without taking other actions."
    return {"hookSpecificOutput": {"hookEventName": kind, "additionalContext": context}}


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {"claude", "codex"}:
        raise SystemExit("Expected host: claude or codex")
    host = sys.argv[1]
    variable = "CLAUDE_PLUGIN_DATA" if host == "claude" else "PLUGIN_DATA"
    data = os.environ.get(variable)
    if not data or not Path(data).is_absolute():
        print("{}")
        return
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict):
            raise ValueError("Expected hook object")
        result = handle(event, Path(data), host)
        print(json.dumps(result))
    except (OSError, ValueError, UnicodeError):
        # Advisory mode must never block the agent or expose the prompt.
        print("KISS session hook could not load mode state.", file=sys.stderr)
        print("{}")


if __name__ == "__main__":
    main()
