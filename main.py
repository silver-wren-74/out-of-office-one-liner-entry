#!/usr/bin/env python3
"""Out-of-office one-liner: writes a single warm, witty auto-reply line."""
import os

LINE = "Out until Monday 9am — Dave's got my inbox and replies faster than I ever did. He only charges coffee."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
