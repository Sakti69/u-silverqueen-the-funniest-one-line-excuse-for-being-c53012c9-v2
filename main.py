"""One-line excuse for being late (v2, revised pick).

Three variants scored against the judge brief (funny first read,
believable to a boss/teacher/friend, specific voice, readable at a
glance):
A. "Sorry I'm late — my bus arrived on time for once, so I assumed
   it was the wrong one and watched it leave." (105 chars)
B. "Sorry I'm late — my phone said 8:04, my watch said 8:20, and I
   went with the opinion I liked." (93 chars)
C. "Sorry I'm late — I sat down to put my shoes on, ready to go, and
   woke up fully dressed an hour later." (101 chars)

Revision: B is dry but the fault (picking the nicer clock) reads
careless and the two times need a beat to unpack; C is believable
but the accidental-nap trope is common in a 7k-entry field. A wins:
a specific, original scene anyone who rides a usually-late bus
recognises, self-deprecating rather than blaming anyone, and the
twist lands in the last three words, "watched it leave".
"""
import os

LINE = (
    "Sorry I'm late — my bus arrived on time for once, so I assumed "
    "it was the wrong one and watched it leave."
)


def validate(line: str) -> str:
    assert line == line.strip() and line
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.encode("utf-8").decode("utf-8") == line
    assert line.startswith("Sorry I'm late — my bus arrived on time")
    assert line.endswith("watched it leave.")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
