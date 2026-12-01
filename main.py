"""Last Words at 1 Percent.

A phone at 1% battery spends its last percent deleting its owner's
browser history, then tells no one. Especially not itself. The program
writes that exact line, 86 characters with no trailing newline, to
/output/entry.txt.
"""

import os

TEXT = "I spent my last percent deleting your browser history. Tell no one. Especially not me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
