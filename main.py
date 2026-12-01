"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog/release-note line (<=160 characters) for an
everyday habit to <output_dir>/entry.txt.

Python 3.13, standard library only. No network, no secrets, no tempfiles:
the output file is written directly with open() and chmod 0644 so the
grader can read it.
"""

import os

ENTRY = (
    "v4.0.2: Alarm snoozed 5 times before 07:00. "
    "Root cause: user sets it for 06:00 nightly, fully aware. "
    "Status: won't fix. (BUG-0600)"
)


def verify(path: str) -> None:
    """Re-read the written file and enforce the competition gate.

    The gate requires UTF-8 text of 1 to 160 characters, not only
    whitespace, as a single line. Fail loudly instead of shipping a
    bad entry.
    """
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text.strip(), "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
