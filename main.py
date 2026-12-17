"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by the pillow defending itself
for making them late. Standard library only. The boss texting
the pillow is the alibi's evidence: the pillow kept no calendar.
"""

import os
import stat

LINE = (
    "At 7:03 he flipped me to the cold side, at 7:12 he drooled on me, "
    "and by 7:40 his boss was texting ME like I was the one with a calendar."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "Line must be one line."
    assert len(LINE) <= 160, "Line exceeds 160 characters."

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)

    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "Written entry does not match LINE."
    assert stat.S_IMODE(os.stat(output_path).st_mode) == 0o644

    print(LINE)


if __name__ == "__main__":
    main()
