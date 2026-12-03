"""Where the GPS Finally Gives Up.

Writes the one line the GPS says out loud at the moment it gives up,
to entry.txt in the output directory.
"""

import os

ENTRY = "I'm done. I've been lying to you for the last ten minutes — there is no road here. There never was."

MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check: read back what was written and verify the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match"
    assert 1 <= len(written) <= MAX_CHARS, "written entry fails the 1-200 char gate"
    print(f"Wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
