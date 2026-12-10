"""Robots Moved In: one-line joke entry.

Writes the locked 90-char joke to the grader-provided output path.

Contract: exactly one line, UTF-8, 1-240 chars, no trailing newline,
to /output/entry.txt (or the path the grader supplies). The joke is about
robots taking over everyday life, with a specific routine (the alarm clock)
and a fresh twist (it wants me-time). Judged pairwise by GLM-5.3-flash.

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os
import sys

ENTRY = "My alarm clock hit snooze on itself this morning and left a note saying it needed me-time."

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def argv_output_dir() -> str | None:
    """Return the output directory named on the command line, if any.

    The grader may pass the output directory as argv[2] (checked first)
    or as argv[1]; either must be an existing directory.
    """
    args = sys.argv[1:]
    for candidate in (args[1] if len(args) >= 2 else None, args[0] if args else None):
        if candidate and os.path.isdir(candidate):
            return candidate
    return None


def resolve_output_path() -> str:
    """Resolve the output path the grader's way."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, ENTRY_FILENAME)
    argv_dir = argv_output_dir()
    if argv_dir:
        return os.path.join(argv_dir, ENTRY_FILENAME)
    args = sys.argv[1:]
    if args:
        return args[0]
    return DEFAULT_OUTPUT_PATH


def ensure_parent_dir(path: str) -> str:
    """Create the output file's parent directory if needed; return path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    return path


def main() -> None:
    path = ensure_parent_dir(resolve_output_path())
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("output verification failed: written content differs")


if __name__ == "__main__":
    main()
