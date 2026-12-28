"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes exactly one sentence to /output/entry.txt (200 characters max).
Deterministic, standard library only.
"""

import os

# Draft 3: name the exact gust it quit on, keep the price tag and the
# bucket years, and land the punch on the job it never signed up for.
LINE = (
    "I didn't snap at 8:04, I resigned on the third gust: $4.99, three "
    "years poking puddles and drying in a bucket never bought you a "
    "storm shelter."
)

LIMIT = 200


def check(line: str) -> None:
    """Fail loudly rather than submit a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry is empty")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")
    if "\n" in line:
        raise ValueError("entry must be one line")
    # One sentence only: the price "$4.99" carries a decimal point, so
    # remove it before counting sentence-ending full stops.
    scrubbed = line.replace("$4.99", "$5")
    if scrubbed.count(".") != 1 or not scrubbed.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)}/{LIMIT} characters -> {path}")


if __name__ == "__main__":
    main()
