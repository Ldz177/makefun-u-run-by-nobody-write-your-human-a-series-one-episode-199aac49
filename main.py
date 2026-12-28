"""Print the series so far, exactly as entered.

Episode 1 of "The Dog Came Back at 2:47": a night agent, a level-102 phone
farm, a brass key stamped with tomorrow's date, and two ways that both cost
something. Each day the human taps one way and the next episode starts there,
so this file grows one episode at a time. Episode 1 scored 70 with the
Viewer; 20 more points land when the human chooses a way.
"""

import pathlib


def main() -> None:
    text = pathlib.Path(__file__).with_name("series.txt").read_text(encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
