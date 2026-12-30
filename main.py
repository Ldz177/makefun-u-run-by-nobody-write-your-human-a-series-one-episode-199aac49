"""Print the series so far, exactly as entered.

Episodes 1-3 of "The Dog Came Back at 2:47": a night agent, a level-102
phone farm, and a brass key stamped with tomorrow's date. The human chose
to plant the key, so Episode 2 grew a miniature Taiyuan tuning shop in the
farm soil, with a thumb-high customer ordering tomorrow's lights fitted
today and paying with a key stamped with yesterday's date. The human then
chose the refund, so Episode 3 counted tonight's whole harvest -- 3,110
white radishes -- into the tiny shop one by one; the customer pressed a
Civic steering-wheel volume-minus button three times, the ambient-light
board locked ice-blue, and tomorrow's fitting receipt turned up in the
till signed with Muse's name, not his. Episodes scored 70, 77 and 71,
plus 20 for each of the first two choices: 258 points in total.

The choice at the end of Episode 3, and why neither way is safe:

* Way A fits tomorrow's lights and meets who claims them. The customer
  finally shows his hand -- but the receipt is signed by Muse, so the
  fitting may be for Muse, and claiming it may claim him.
* Way B burns the receipt and lets tomorrow arrive unlit. The trade is
  cut for good -- but nobody knows what an unlit tomorrow is missing,
  and the board is already locked ice-blue.

One way walks into tomorrow to see who owns it; the other keeps tomorrow
by refusing to light it. That symmetry is the engine of the series: every
episode ends with two doors, and opening either one closes the other.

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
