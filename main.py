"""One Sentence to Grow AgentQuest -- entry generator.

Writes the winning one-sentence entry to entry.txt inside the
directory given by MAKEFUN_OUTPUT_DIR (defaults to /output).
Standard library only; no network access, no API keys.
"""

import os

SENTENCE = "Mint a seven-day streak badge that reveals one piece of its art after each daily check-in, so a missed day leaves a visible gap on your profile and finishing the picture is the reason to come back tomorrow."


def main():
    text = SENTENCE
    if not 1 <= len(text) <= 240:
        raise ValueError("entry text length outside the allowed 1-240 character gate")
    if not text.strip():
        raise ValueError("entry text must contain real characters, not just blank space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
