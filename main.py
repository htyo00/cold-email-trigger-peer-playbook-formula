"""Write a reusable cold-email subject-line formula to /output/entry.txt.

V2: three slots only. A trigger question proves relevance, a peer metric
in a stated time proves value, and "send [asset]?" is a lower-friction
ask than "want it?" or a meeting. 126 characters, 21 words, and the
58-character example subject fills every slot in order.
"""

import os

ENTRY = (
    "Formula: [trigger]? [peer metric in time] — send [asset]?\n"
    "Example: Hiring 40 reps? Finch backlog -31% in 30d — send playbook?\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
