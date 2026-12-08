#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — program/v1.

Writes one line (<=200 chars) that a CAPTCHA challenge says to the human
trying to prove they are not a robot. Deterministic: same bytes every run.
"""

import os

ENTRY = "Please select all the traffic lights. No rush \u2014 unlike you, I have nowhere else to be. Ever."


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 200, f"entry too long: {len(text)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
