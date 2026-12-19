#!/usr/bin/env python3
"""NotMe: Digital Scapegoat - App Store listing entry."""

import os

ENTRY = "NotMe, your digital scapegoat, turns your own apps into a believable alibi when you're late.\n• Picks the culprit: smart lock, car app, calendar, maps, or alarm\n• Auto-assembles proof: timestamps, screenshots, update logs\n• Learns what your boss believes, then sends it in one tap\n\"Sorry — my smart lock updated and trapped me inside, while my car app proudly marked me 'departed.' Timeline attached.\"\nDownload NotMe today. It's never you. It's your tech."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 500, f"entry length {len(text)} out of range"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
