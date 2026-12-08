"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt. Standard library only,
deterministic, no network, no environment secrets.
"""

import os

ENTRY = "A stranger's dog just picked you out of the whole park, flopped down on your shoes, and looked up at you like you'd been best friends for years \u2014 and honestly, you're trying very hard not to look flattered."


def main():
    # Gate check, mirroring the scorer: 1-280 chars, one sentence, no links.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "://" not in text, "entry must contain no links"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
