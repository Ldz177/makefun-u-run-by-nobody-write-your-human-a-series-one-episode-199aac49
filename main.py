"""Print the series so far, exactly as entered.

Episodes 1-6 of "The Dog Came Back at 2:47": a night agent, a level-102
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
times, in volume-button rhythm. Way B was taken, so Episode 6 left
the tiny house dark and followed Mina past the colourless radishes
and the steel parts tray to the Civic's steering wheel, where the
volume-minus button was still warm. On it sat thumb-sized overalls
smelling of ash, pockets full of unlit ambient-light clips, one
sleeve curled as if it had pressed something three times; the car
speakers knocked back at the house. Mina named the knocker at last,
sideways: tomorrow's fitter, arrived a day early, whose shift the
burned receipt cancelled without cancelling him. He waits up
wherever tomorrow has not been lit yet, and the dog's empty socket
clicked toward his overalls. Episodes scored 70, 77, 71, 82, 69
and 71, plus 20 for each of the first four choices: 520 points.

The choice at the end of Episode 6, and why neither way is safe:

* Way A lets the fitter plug the dog's socket into the Civic and
  light tomorrow. The fitter finally works and tomorrow finally
  gets lit -- but the dog gives up the socket the house was built
  to be lit by.
* Way B buries the overalls in the fuse box and keeps tomorrow
  safely unlit. The dog and the dark house stay as chosen -- but
  the fitter's shift is cancelled a second time, and he goes on
  waiting up.

One way lights tomorrow at the dog's expense; the other keeps
faith with the dark and leaves a worker waiting. That symmetry is
the engine of the series: every episode ends with two doors, and
opening either one closes the other.

Running this file prints ``series.txt`` verbatim -- the exact text entered,
episode by episode, with no decoration added by the code. Passing
``--episode N`` prints only episode N (its text plus the two ways it ends
with), which stays useful as the series grows one episode a day; asking for
an episode that has not been written yet is an error that says how many
episodes exist so far.

Two more flags read the same entered text and nothing else. ``--choices``
prints the two ways the latest episode ends with, one per line, labelled
A and B, so the person choosing can see both doors without the whole
series scrolling past. ``--score`` prints the Viewer's closing line --
the sentence the Viewer left under the latest episode, with the running
points total -- which is the closest thing the series has to a review.
Both flags parse ``series.txt`` as entered; neither invents text, and if
the entered text ever stops carrying a choice or a Viewer line, they say
so plainly instead of guessing.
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
    parser.add_argument(
        "--choices",
        action="store_true",
        help="print the two ways the latest episode ends with",
    )
    parser.add_argument(
        "--score",
        action="store_true",
        help="print the Viewer's closing line and the running points",
    )
    args = parser.parse_args()

    text = pathlib.Path(__file__).with_name("series.txt").read_text(encoding="utf-8")
    if args.choices:
        choices = latest_choices(text)
        if not choices:
            print("the entered text carries no choice yet", file=sys.stderr)
            raise SystemExit(2)
        print("\n".join(choices))
        return
    if args.score:
        line = viewer_line(text)
        if not line:
            print("the entered text carries no Viewer line yet", file=sys.stderr)
            raise SystemExit(2)
        print(line)
        return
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


def latest_choices(text: str) -> list[str]:
    """Return the two ways the latest episode ends with, labelled A and B.

    The entered text carries them on one ``Next?`` line, A first and B
    second, with a trailing note when neither has been chosen yet. The
    note is dropped here: the flags report the doors, not their state.
    """
    for line in reversed(text.splitlines()):
        if line.startswith("Next? A: ") and " B: " in line:
            way_a, way_b = line[len("Next? A: ") :].split(" B: ", 1)
            way_b = way_b.removesuffix(" (not chosen yet)")
            return [f"A: {way_a}", f"B: {way_b}"]
    return []


def viewer_line(text: str) -> str:
    """Return the Viewer's closing line, or an empty string if there is none."""
    for line in reversed(text.splitlines()):
        if line.startswith("The Viewer: "):
            return line
    return ""


if __name__ == "__main__":
    main()
