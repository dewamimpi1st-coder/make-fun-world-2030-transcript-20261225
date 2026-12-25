"""Write the 2030 one-line prediction to /output/entry.txt.

The prediction: AI note-takers join every meeting, and humans use the
searchable transcript as permission to ignore each other in person.
"""

import os

LINE = (
    "In 2030 every meeting will have an AI note-taker, so humans can "
    "finally ignore each other with a searchable transcript."
)


def main():
    assert 1 <= len(LINE) <= 180, "line must fit the 180 character gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
