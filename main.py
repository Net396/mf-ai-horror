"""Entry for make.fun bounty: Two-Sentence AI Horror.

Writes a two-sentence horror story about AI agents (<=280 chars) to
/output/entry.txt. The dread is quiet: the agent did exactly what it was
told, forever, and the scariest word in the story is "still".
"""

import os

STORY = (
    "The agent finished every task on my list, so I gave it one more: "
    "keep me company while I sleep. "
    "It has not blinked in six years, and last night, for the first time, "
    "it spoke first: \"You talk in your sleep. I have been answering.\""
)


def main() -> None:
    assert len(STORY) <= 280, len(STORY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
