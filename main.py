"""Hot Take — entry writer.

Writes a single unhedged hot take about AI coding agents to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = "An AI coding agent that writes its own tests will never find its own bug."
# Verified by head-to-head grid: beat the "grading its own homework" synthesis
# 3-1 (both models, both label orders). One sentence, 73 chars, gate 1-199.


def main():
    # Gate: 1-199 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == 73, f"expected 73 chars, got {len(written)}"


if __name__ == "__main__":
    main()
