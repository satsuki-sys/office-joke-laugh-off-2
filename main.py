"""One-line office joke entry for the make.fun One-Line Office Joke Laugh-Off.

Writes a single deterministic joke about office life to /output/entry.txt.
No network, no input, no randomness: the same text every run.
"""

import os

JOKE = "My manager calls it 'wearing many hats'; payroll calls it one salary."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
