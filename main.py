"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to /output/entry.txt.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "You copied an address, pasted it, and, half asleep at 2 a.m., hit send "
    "without checking the first four characters \u2014 and $600 of USDT went "
    "to a stranger\u2019s wallet forever. There is no support desk, no undo "
    "button, no \u2018oops\u2019 in crypto. Just a transaction hash and "
    "silence. That silence cost you a "
    "month\u2019s rent.\n"
    "\n"
    "So now: check the first and last four characters, send a test amount "
    "first, and never rush a transfer to save thirty seconds. Slow is cheap. "
    "Fast is expensive.\n"
    "\n"
    "\u2014 You"
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
