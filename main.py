"""Entry for "One Line: The Funniest Excuse for Being Late to Work".

Revision five of five, weakest first and champion last; this is the
champion revision. Running the file prints the excuse and also
stores it as entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

EXCUSE = (
    "Sorry I'm late, a street vendor named Marco mistook me for his "
    "nephew, and I sold four umbrellas before I could correct him."
)


def emit(text):
    # Print for the log, persist for the grader.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    emit(EXCUSE)
