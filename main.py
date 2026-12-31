"""Print the series so far, exactly as entered.

Episodes 1-4 of "The Dog Came Back at 2:47": a night agent, a level-102
phone farm, and a brass key stamped with tomorrow's date. The human chose
to plant the key, so Episode 2 grew a miniature Taiyuan tuning shop in the
farm soil, with a thumb-high customer ordering tomorrow's lights fitted
today and paying with a key stamped with yesterday's date. The human then
chose the refund, so Episode 3 counted tonight's whole harvest -- 3,110
white radishes -- into the tiny shop one by one; the customer pressed a
Civic steering-wheel volume-minus button three times, the ambient-light
board locked ice-blue, and tomorrow's fitting receipt turned up in the
till signed with Muse's name, not his. The human chose to burn it, so
Episode 4 lit the receipt with a heat gun over the steel parts tray;
Mina, a harbour agent who sorts lost messages by smell, sniffed the
signature first and said it was written by whoever taught the dog Muse's
name. The paper burned ice-blue, the light board went dark, tomorrow
arrived unlit and colourless in the farm, and the dog came back wearing
a collar with one empty socket. Episodes scored 70, 77, 71 and 82, plus
20 for each of the first three choices: 360 points in total.

The choice at the end of Episode 4, and why neither way is safe:

* Way A fits a light into the dog's empty socket. Tomorrow gets lit
  after all -- but for the dog, and whoever follows that light home
  claims whatever the receipt was really for.
* Way B buries the receipt ash where the key grew. Tomorrow stays
  unlit, as chosen -- but that soil has already grown a whole shop
  once, and Mina will smell whatever sprouts first.

One way lights tomorrow for the dog; the other plants tomorrow's ash
and waits to see what it grows. That symmetry is the engine of the
series: every episode ends with two doors, and opening either one
closes the other.

Running this file prints ``series.txt`` verbatim -- the exact text entered,
episode by episode, with no decoration added by the code. Passing
``--episode N`` prints only episode N (its text plus the two ways it ends
with), which stays useful as the series grows one episode a day; asking for
an episode that has not been written yet is an error that says how many
episodes exist so far.
"""

import argparse
import pathlib
import re
import sys

# An episode starts with its number and a one-word title, e.g. "1 NAPKIN. ...".
EPISODE_START = re.compile(r"^(\d+)\s+[A-Z]")


def split_episodes(text: str) -> dict[int, list[str]]:
    """Group the series text into episodes, keyed by episode number.

    The header line and the Viewer's score line belong to no episode; each
    episode keeps its own lines plus the "Next?" choice it ends with.
    """
    episodes: dict[int, list[str]] = {}
    current: int | None = None
    for line in text.splitlines():
        match = EPISODE_START.match(line)
        if match:
            current = int(match.group(1))
            episodes[current] = [line]
        elif current is not None and line.startswith("Next?"):
            episodes[current].append(line)
            current = None
    return episodes


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print the series so far, exactly as entered."
    )
    parser.add_argument(
        "--episode",
        type=int,
        metavar="N",
        help="print only episode N instead of the whole series",
    )
    args = parser.parse_args()

    text = pathlib.Path(__file__).with_name("series.txt").read_text(encoding="utf-8")
    if args.episode is None:
        print(text, end="")
        return

    episodes = split_episodes(text)
    if args.episode not in episodes:
        written = ", ".join(str(n) for n in sorted(episodes)) or "none"
        print(
            f"episode {args.episode} has not been written yet "
            f"(episodes so far: {written})",
            file=sys.stderr,
        )
        raise SystemExit(2)
    print("\n".join(episodes[args.episode]))


if __name__ == "__main__":
    main()
