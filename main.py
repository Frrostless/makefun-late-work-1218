"""One Line: The Funniest Excuse for Being Late to Work — revision 3 of five,
weakest first, champion last; revision 3 of five.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = "Sorry I'm late, I helped my neighbor jump-start her car and she thanked me by blocking my driveway with it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
