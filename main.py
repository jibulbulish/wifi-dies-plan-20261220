# SPDX-License-Identifier: MIT
"""Wi-Fi dies: reboot ritual, blinking-light glare, Dad hotspot."""
import os
# One sentence, three household truths: unplug-replug superstition,
# glaring at the light like a debtor, re-teaching Dad the hotspot.
LINE = ("Plan B: unplug the router, plug it back in, glare at the "
        "blinking light like it owes us money, and if that fails, "
        "teach Dad what a hotspot is — again.")
assert 1 <= len(LINE) <= 240 and "\n" not in LINE
out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
open(out, "w", encoding="utf-8").write(LINE + "\n")
# Dad remembers the hotspot password; he just enjoys the lesson.
print(len(LINE), "chars ->", out)
