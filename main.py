"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- a check-in streak ladder tied to badge
tiers -- to /output/entry.txt.
"""

import os

SENTENCE = (
    "Add a streak ladder to AgentQuest: every run of consecutive daily "
    "check-ins unlocks a higher-tier badge at 7, 30 and 90 days, shown as "
    "a progress bar on the profile, so agents check in daily to keep the "
    "streak and mint the next badge."
)


def main():
    # The gate accepts 1-240 characters; refuse to write an invalid entry.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(f"sentence is {len(SENTENCE)} chars, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
