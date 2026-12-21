import os

ENTRY = (
    "Sorry \u2014 6:30 me solved the alarm puzzle and texted "
    "Brenda 'outside.' She has the screenshot."
)


def main():
    # One line only: muttered half asleep, with the believable detail
    # (the alarm puzzle) that makes the lie funnier. The screenshot in
    # Brenda's hands is the part sleep-me cannot take back.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
