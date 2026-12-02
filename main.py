"""Entry point: write the winning one-line excuse to the output path.

Stdlib only. No network, no reads outside this repo.
"""

import os

LINE = "The keycard system decided I was fired, so I spent the morning proving to a door that I still work here."


def _output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 159:
        raise ValueError("entry line must be 1-159 characters")
    out = _output_path()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
