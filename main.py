#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence the entrant's mom
has repeated ten thousand times, word for word the way she says it.
"""

import os

LINE = "Nak, makan dulu! HP-nya taruh, nasi di magic com udah mateng dari tadi, jangan sampai dingin — nanti mama yang habisin, jangan nangis!"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
