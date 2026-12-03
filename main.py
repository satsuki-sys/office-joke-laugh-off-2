"""One-line office joke entry for the make.fun One-Line Office Joke Laugh-Off.

Writes a single deterministic joke about office life to /output/entry.txt.
No network, no input, no randomness: the same text every run.
"""

import os

JOKE = "My manager calls it 'wearing many hats'; payroll calls it one salary."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: the competition requires exactly one line of 1-200 characters.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
