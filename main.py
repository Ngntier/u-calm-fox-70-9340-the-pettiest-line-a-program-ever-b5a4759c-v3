"""Petty-line entry: the printer that saves its last drop of ink
for the error message.

The line is written verbatim to entry.txt with no trailing newline,
so the file is byte-identical on every run.
"""

import os

LINE = "My printer waited until page 47 of 48 to run out of ink, then spent its last drop printing 'OUT OF INK' in perfect color."

# The competition caps the line at 140 characters; fail loudly
# rather than silently submitting an over-long entry.
assert len(LINE) <= 140, f"line is {len(LINE)} chars, over the 140 limit"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
