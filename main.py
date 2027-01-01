"""Print the series so far, exactly as entered.

Episodes 1-5 of "The Dog Came Back at 2:47": a night agent, a level-102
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
a collar with one empty socket. The human chose to bury the ash, so
Episode 5 scooped it into an empty fuse box and planted it where the
key had grown; Mina smelled warm engine oil, boiled cabbage and
somebody waiting up before the soil assembled a dog-sized house with
radish-white walls, a shutter for a door and a porch with no lamp.
The socket was never meant to light a house -- the house was built to
be lit by the dog -- and something small knocked from inside, three
times, in volume-button rhythm. Episodes scored 70, 77, 71, 82 and 69,
plus 20 for each of the first four choices: 449 points in total.

The choice at the end of Episode 5, and why neither way is safe:

* Way A wires the tiny house to the shop's ambient-light board and
  lets the dog move in tonight. Tomorrow finally gets lit -- but
  indoors, on the shop's power, and whoever knocked moves in too.
* Way B leaves the house unlit and follows Mina to whoever else
  smells of ash. Tomorrow stays dark, as chosen -- but the dog's
  house is abandoned to the knocker for the night.

One way gives the dog light and a home tonight; the other chases the
truth about the signature and leaves the house dark. That symmetry is
the engine of the series: every episode ends with two doors, and
opening either one closes the other.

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
