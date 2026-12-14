"""The unsent boss message, rendered with string.Template.

Revision pass: dropped a generic complaint about meetings and kept one
exact moment -- the Friday 11:47 p.m. 'quick question' -- with the sting
saved for the final clause.
"""
from pathlib import Path
from string import Template

UNSENT = Template(
    "Next time your $day $time '$ask' lands, "
    "ask the version of me who's paid to be awake."
)

MOMENT = {"day": "Friday", "time": "11:47 p.m.", "ask": "quick question"}


def compose(moment: dict[str, str]) -> str:
    text = UNSENT.substitute(moment)
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line length {len(text)} out of range")
    # Coordinator revision: exact moment in, sting last, nothing after it.
    # The ask stays in quotes so it reads as the boss's own words.
    assert "'quick question'" in text
    assert "Friday 11:47 p.m." in text
    assert text.endswith("paid to be awake.")
    return text


def main() -> None:
    line = compose(MOMENT)
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("output").mkdir(exist_ok=True)
        Path("output/entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
