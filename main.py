#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes our duel-winning line to /output/entry.txt.
Winner of the 8-draft duel test: ultra-short, one concrete image
(knocking the glass off at 3 a.m.) + one absurd specific twist
(a performance review), in the cat's voice.
"""
import os

LINE = "I knocked the glass off at 3 a.m. as a performance review. He failed."

def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
