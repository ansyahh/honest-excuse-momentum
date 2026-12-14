"""Write one honest excuse for a missed deadline to /output/entry.txt.

The line is built from three beats so the confession stays concrete:
how many times the work was restarted, what actually got finished each
time, and the self-deception that let the deadline slip.
"""

import os

RESTARTS = 3
FINISHED_EACH_TIME = "the introduction"
SELF_DECEPTION = "mistook all that restarting for momentum"


def build_excuse() -> str:
    times = {1: "once", 2: "twice"}.get(RESTARTS, f"{RESTARTS} times")
    line = (
        f"Honestly, I started it {times}, finished {FINISHED_EACH_TIME} "
        f"{times}, and {SELF_DECEPTION}."
    )
    if not 1 <= len(line) <= 280:
        raise ValueError(f"excuse is {len(line)} characters, outside 1-280")
    if "\n" in line or line != line.strip():
        raise ValueError("excuse must be exactly one clean line")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_excuse())


if __name__ == "__main__":
    main()
