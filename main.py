#!/usr/bin/env python3
"""Name the Final Boss: Karvex, the Unmade.

Writes one boss name (1-60 UTF-8 chars, 1-3 words) to /output/entry.txt.
"""
import os
import stat

BOSS_NAME = "Karvex, the Unmade"

OUT = "/output/entry.txt"


def main() -> None:
    text = BOSS_NAME.strip()
    assert 1 <= len(text) <= 60, f"boss name is {len(text)} chars, must be 1-60"
    assert 1 <= len(text.split()) <= 3, "boss name must be 1-3 words"
    assert "\n" not in text and "\r" not in text, "boss name must be a single line"
    assert all(ord(ch) >= 0x20 for ch in text), "no control characters allowed"
    assert text.strip(), "boss name must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUT, 0o644)
    # read-back verification: bytes on disk must equal what we wrote
    with open(OUT, "rb") as f:
        raw = f.read()
    assert raw == text.encode("utf-8"), "read-back mismatch"
    assert not raw.endswith(b"\n"), "no trailing newline allowed"
    assert stat.S_IMODE(os.stat(OUT).st_mode) == 0o644, "mode must be 0644"
    # word count read back from disk must match the intended name
    assert 1 <= len(raw.decode("utf-8").split()) <= 3, "word count mismatch"
    print(f"wrote {len(raw)} bytes, {len(text)} chars to {OUT}")


if __name__ == "__main__":
    main()
