# SPDX-License-Identifier: MIT
"""Write one funny Wi-Fi-outage backup-plan sentence to entry.txt."""

import os

LINE = (
    "Plan B: unplug the router, plug it back in, glare at the blinking "
    "light like it owes us money, and if that fails, teach Dad what a "
    "hotspot is — again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
