"""One Line: The Funniest Excuse for Being Late to Work — revision 4 of five,
weakest first, champion last; revision 4 of five.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = "Sorry I'm late, the coffee cart lady remembered my order, my name, and that I still owe her $3 from Tuesday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
