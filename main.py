#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Ten candidates were drafted in CANDIDATES.md. The pick escalates through
three concrete details an assistant plausibly holds by 2030 (coffee order,
blood pressure, which cousin to mute) and saves the twist for the back
half: privacy itself becomes the $19.99-a-month product. The revision cut
filler ("readings", "exactly", "every month") so the price tag lands
harder. Writes the single line (152 characters, limit 180) to entry.txt.
"""

import os

LINE = (
    "By 2030, my AI assistant will know my coffee order, my blood "
    "pressure, and which cousin to mute — and charge me $19.99 a month "
    "to keep all three secret."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} characters, limit is 180"
    assert LINE.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
