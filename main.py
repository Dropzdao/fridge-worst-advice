#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry (program/v1).

Writes one line of terrible advice from a smart doorbell to /output/entry.txt.
No arguments, no network, no secrets.
"""

import os

ENTRY = "I told the man at the door you're dead \u2014 stay quiet, I'll handle the small talk."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
