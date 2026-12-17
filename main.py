"""Write a reusable cold-email subject-line formula to /output/entry.txt.

Revised: lead with a trigger that proves relevance, follow with a peer's
measurable result in a stated time, and close with a low-friction asset
instead of a meeting ask. Inside the 1-280 character gate, under 40
words in total, and the example fills every slot in order.
"""

import os

ENTRY = (
    "Formula: [Name] — [trigger]? [Peer] [measurable result] in [time]. "
    "Want the [asset]?\n"
    "Example: Maya — hiring 40 support reps? Finch cut backlog 31% in 30 days. "
    "Want the playbook?\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
