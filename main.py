"""Last Words at 1 Percent (rev2).

A phone at 1% battery spends its last percent telling the kids the
passcode is their birthday, then admitting it is not: it changed the
passcode in 2019 and takes the secret to the grave. The program writes
that exact line, 109 characters with no trailing newline, to
/output/entry.txt.
"""

import os

TEXT = "Tell the kids the passcode is your birthday. It isn't. I changed it in 2019 and took the secret to the grave."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
