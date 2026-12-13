"""Hermes adapter: canonical skills and opt-in per-session engineering mode."""
from pathlib import Path
from threading import Lock

ROOT = Path(__file__).resolve().parent
MODES = {"light", "balanced", "strict", "off"}
OFF = "KISS mode is off. Earlier optional KISS mode guidance no longer applies; explicit skill requests and normal requirements still apply."


def register(ctx):
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        ctx.register_skill(path.parent.name, path)

    # Do not let one gateway session change another session's mode.
    modes = {}
    lock = Lock()
    body = (ROOT / "skills" / "kiss" / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()

    def command(raw_args, *, session_id=""):
        if not session_id:
            return "No active session. Start a session and retry /kiss."
        requested = raw_args.strip().lower()
        if requested and requested not in MODES:
            return "Usage: /kiss [light|balanced|strict|off]"
        with lock:
            current = modes.get(session_id, "off")
            mode = requested or ("balanced" if current == "off" else current)
            if mode == "off":
                modes.pop(session_id, None)
            else:
                modes[session_id] = mode
        return f"KISS mode: {mode} (this session, until restart or finalization)."

    def context(session_id="", **_):
        if not session_id:
            return None
        with lock:
            mode = modes.get(session_id, "off")
        # Hermes may replay old context after restart or mode changes.
        # Explicitly supersede optional guidance; do not inspect untrusted history.
        if mode == "off":
            return {"context": OFF}
        return {"context": f"KISS mode: {mode}. Apply this mode instead of previous optional modes.\n\n{body}"}

    def finalize(session_id=None, **_):
        with lock:
            modes.pop(session_id, None)

    ctx.register_command("kiss", command, description="Set the current session's KISS mode.", args_hint="[light|balanced|strict|off]")
    ctx.register_hook("pre_llm_call", context)
    ctx.register_hook("on_session_finalize", finalize)
