"""Entry for Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence to /output/entry.txt. Pure standard library,
no network, no input.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies completely, I sit facing the router in complete "
    "silence until one of us blinks first, which is unfair because it has "
    "lights and I have feelings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
