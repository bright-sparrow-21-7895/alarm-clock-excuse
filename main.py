"""Write the alarm clock's funniest excuse to /output/entry.txt.

The entry is a single line, spoken in the first person by an
alarm clock that failed to wake its owner: it hit snooze on
itself and also needed five more minutes. The program writes
the line exactly as-is, in UTF-8, with no trailing newline.
"""

import os

ENTRY = "Sorry — I hit snooze on myself. Even I need five more minutes."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    # Write the line verbatim: no trailing newline, per the gate.
    f.write(ENTRY)
