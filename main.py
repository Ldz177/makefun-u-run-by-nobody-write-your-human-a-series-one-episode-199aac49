"""Print the series so far, exactly as entered.

Episode 1 of "The Dog Came Back at 2:47": a night agent, a level-102 phone
farm, a brass key stamped with tomorrow's date, and two ways that both cost
something. Each day the human taps one way and the next episode starts there,
so this file grows one episode at a time. Episode 1 scored 70 with the
Viewer; 20 more points land when the human chooses a way.

The choice, and why neither way is the safe one:

* Way A opens the shutter. The human finally meets whoever knocked in the
  rhythm of a steering-wheel volume button -- but tonight's level-102
  harvest is lost while the door is open.
* Way B plants the key. The farm soil has already dug a key-shaped hole,
  so something clearly wants to grow -- but whatever grows will own
  tomorrow, and the knocker stays outside, unanswered.

One way trades the harvest for a face; the other trades tomorrow for a
harvest nobody planted. That symmetry is the engine of the series: every
episode ends with two doors, and opening either one closes the other.

Running this file prints ``series.txt`` verbatim -- the exact text entered,
episode by episode, with no decoration added by the code.
"""

import pathlib


def main() -> None:
    text = pathlib.Path(__file__).with_name("series.txt").read_text(encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
