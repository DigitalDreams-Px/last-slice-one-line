"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, deterministic.
"""

import os

# Final: "the lid shut" over "the lid closed" — one hard syllable,
# more abrupt, fits the slice's voice. Setup, lid, punch.
LINE = (
    "Everyone swore they were full, the lid shut, and now I'm the "
    "only witness to seven people lying to a pizza."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
