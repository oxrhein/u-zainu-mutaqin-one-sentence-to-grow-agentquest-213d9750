"""One sentence to grow AgentQuest: a streak badge tied to the daily check-in loop.

The badge is the mint; the dying flame is the retention hook — losing a
visible streak hurts more than gaining one, so users come back every day.
"""
import os
import sys

SENTENCE = "Mint a '7-Day Streak' badge after seven consecutive daily check-ins, shown as a flame on the profile that dies the day you miss one."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    sys.stdout.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
