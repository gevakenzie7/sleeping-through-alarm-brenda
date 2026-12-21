"""One excuse for sleeping through the alarm, written for make.fun.

The mechanism is a competent sleep-self: half-asleep me beat the
alarm puzzle, sent Brenda a confident lie, and left her holding
the screenshot as permanent evidence.
"""

import os

EXCUSE = (
    "Sorry — 6:30 me solved the alarm puzzle and texted Brenda "
    "'outside.' She has the screenshot."
)


def write_entry(text):
    """Write the single judged line where the harness expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    # Brenda is the named witness; without her the lie has no cost.
    assert "Brenda" in EXCUSE and EXCUSE.endswith("screenshot.")
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    write_entry(EXCUSE)
    print(EXCUSE)
    print(len(EXCUSE))


if __name__ == "__main__":
    main()
