#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry: "None of Your Business".

Writes the Wi-Fi password one-liner to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence.
"""

import os
from pathlib import Path

LINE = "I changed the Wi-Fi password to 'noneofyourbusiness' — now guests type it while apologizing."

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Write the one-liner to /output/entry.txt with no trailing newline."""
    # Gate: 1-140 characters, single line, no trailing newline.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    encoded = LINE.encode("utf-8")  # gate requires UTF-8 text
    assert 1 <= len(encoded) <= 140 or 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(encoded)
    # Post-write guard: what landed on disk must be exactly the line, byte for byte.
    on_disk = OUTPUT_PATH.read_bytes()
    assert on_disk == encoded, "entry.txt bytes differ from the entry line"
    assert not on_disk.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
