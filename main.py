#!/usr/bin/env python3
"""Battery at 12 Percent: the funniest one-line excuse, for make.fun.

Writes a single excuse (at most 140 characters) to /output/entry.txt.
The battery confesses it actually died at forty percent and has been
acting ever since: the sudden death at twelve is not a charge running
out, it is a performance ending -- award accepted, stage exited. The
arithmetic (40 minus 28 points of acting lands exactly on 12) is the
quiet second joke under the confession.
"""

from pathlib import Path

EXCUSE = (
    "I died at 40%. The last 28 points were acting, so at 12% "
    "I'm accepting my award and leaving the stage."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the gate rules locally: one line, 1..140 chars, real text."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters, over {MAX_CHARS}")
    text.encode("utf-8")  # must be encodable as UTF-8 for the gate
    return text


def output_path() -> Path:
    """Return /output/entry.txt in the sandbox, else a local output dir."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    excuse = validate(EXCUSE)
    path = output_path()
    path.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {path}")
    print(excuse)


if __name__ == "__main__":
    main()
