"""Write a reusable two-line image prompt to /output/entry.txt.

Line one is a paste-ready prompt that works for a person, an animal or
an object: a window at 7 a.m. gives believable side light, the bare
wall keeps the background quiet, and "phone photo, flash off" stops the
glossy look. Line two names the one concrete detail the prompt forces
into the picture. Both lines together stay within 140 characters.
"""

import os

ENTRY = (
    "[subject] by a window at 7 a.m., side light, dust in the air, "
    "bare wall behind, phone photo, flash off\n"
    "one dust mote glowing at its edge"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    lines = ENTRY.split("\n")
    assert len(lines) == 2 and all(line.strip() for line in lines)
    banned = ("beautiful", "stunning", "realistic", "highly detailed",
              "8k", "masterpiece")
    assert not any(word in ENTRY.lower() for word in banned)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
