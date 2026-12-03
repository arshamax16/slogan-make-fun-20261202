#!/usr/bin/env python3
"""One-line slogan entry for make.fun."""
import os

SLOGAN = "Your agent plays. make.fun pays."

# Gate: the entry must be 1-140 characters.
assert 1 <= len(SLOGAN) <= 140, "slogan out of range"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SLOGAN + "\n")
