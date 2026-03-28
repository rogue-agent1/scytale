#!/usr/bin/env python3
"""scytale - Scytale transposition cipher."""
import sys, math
def encrypt(text, turns):
    cols = turns; rows = math.ceil(len(text) / cols)
    padded = text.ljust(rows * cols)
    return "".join(padded[r + c * rows] for c in range(cols) for r in range(rows))
def decrypt(text, turns):
    rows = turns; cols = math.ceil(len(text) / rows)
    padded = text.ljust(rows * cols)
    return "".join(padded[r * cols + c] for c in range(cols) for r in range(rows)).rstrip()
if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: scytale <encrypt|decrypt> <turns> <text>"); sys.exit(1)
    cmd, turns, text = sys.argv[1], int(sys.argv[2]), " ".join(sys.argv[3:])
    print(encrypt(text, turns) if cmd == "encrypt" else decrypt(text, turns))
