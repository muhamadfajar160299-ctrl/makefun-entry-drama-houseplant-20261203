"""Drama Queen Houseplant: one dramatic line from a neglected houseplant.

The program writes a single line of text to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR.
"""

import os


def main():
    line = (
        "Twelve days without a drop, and you told guests I'm 'thriving' "
        "\u2014 I'm not thriving, I'm rehearsing my own funeral "
        "in your living room."
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
