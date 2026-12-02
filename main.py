"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only, deterministic, no network.
"""

import os

LINE = "My bed filed a formal appeal this morning, won the hearing, and kept me in custody until noon."


def main():
    """Validate the line against the gate, then write it out."""
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"line must be 1-159 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Post-write check: what landed on disk must be exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
