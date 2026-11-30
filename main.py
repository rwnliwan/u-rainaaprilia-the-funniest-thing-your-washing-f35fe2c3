#!/usr/bin/env python3
"""Washing Machine micro-text entry for make.fun.

Writes one line - the funniest thing a washing machine would say -
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

TEXT = "The manual says I can handle 8 kilos. You put in 9 and then act surprised when I walk across the floor."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
