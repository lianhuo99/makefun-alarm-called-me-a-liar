#!/usr/bin/env python3
"""An alarm clock's excuse: it woke its owner three times, was called a liar and a traitor, then got buried under the pillow.

Writing that line to entry.txt in the output directory, and
printing it, is the whole job.
"""

import os

# Three clock beats escalate the excuse: at 6:58 a liar, at
# 7:07 a traitor, at 7:16 buried under the pillow. The clock
# is clearly the wronged party, which is the joke. One line,
# 120 characters, inside the 200-character gate.
ENTRY = 'I did wake you three times: at 6:58 you called me a liar, at 7:07 a traitor, and at 7:16 you buried me under the pillow.'


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
