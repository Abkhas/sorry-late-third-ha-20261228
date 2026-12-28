# SPDX-License-Identifier: MIT
"""Sorry I'm Late: the one-line excuse contest — entry line.

Brief, in order: one line, at most 160 characters, the funniest
excuse for a late reply that still reads like an excuse a person
would really send; a genuine late-reply excuse first, then a
surprise or fresh angle (never the dead phone, the lost signal,
or a meme), then single-breath snap, then light plausibility,
then screenshotable and stealable. A wink of plausibility beats
a tall tale.

Lanes weighed in-session:
1. The shower stall — staying under the water because the reply
   waits outside the bathroom. Recognizable, but the excuse is
   really about avoiding the person, and everyone has sent some
   version of the long-shower line before.
2. The calendar person — blaming a reminder that fired at the
   wrong hour. Concrete, yet it reads as an alibi about software,
   not a confession about the sender, so the laugh stays thin.
3. The fridge hour — opening the fridge repeatedly while the
   message sat unanswered. Physical and specific, but the fridge
   does no work: swap in any appliance and nothing changes.
4. The dreamed reply — napping, answering perfectly in the dream,
   waking convinced it was sent. Fresh and plausible, but the
   dream does the funny part offstage and the line ends explaining
   the confusion instead of landing a button.
5. The named neighbour's fence — a tall tale with a proper noun.
   The brief warns against exactly this: plausibility drains out
   and the reader stops believing anyone would send it.
6. The punctuation deliberation — drafting the reply early, then
   losing hours to one tiny tonal decision inside it. This is the
   genuine article: everyone has stared at a finished message and
   edited the laugh instead of sending it. The concrete detail is
   the count of ha's, the decision is whether a third one is
   needed, and the delay prices itself — six hours for one ha.

Lane 6 shipped first in its plain form: drafted at 9, six hours
deciding if 'haha' needed a third ha, verdict delivered flat.
It ties the strongest rival shape because the recognition is
instant, but its last beat only answers the question it asked.
The leap keeps the same mechanism and escalates the button:
the third ha is no longer punctuation, it is a witness. It has
been sitting in the draft for six hours and has now seen things.
That turns a decision into a consequence — the sender is not
just late, they are apologizing for what the delay did to the
laugh itself — while staying exactly as sendable as the plain
form. Same confession, one stranger final image, no extra setup.

Winner: "Sorry — I drafted this at 9, then spent six hours
deciding if 'haha' needed a third ha. The third ha has now seen
things." One line, under the 160 gate; the program validates
the gate (length, one line, not only white space) before
writing, raising ValueError on any violation.

Revision note (after running it): the line measures 121
characters, not the 120 first estimated — the em dash and the
two spaces around it are easy to undercount by eye — and the
write appends the trailing newline, so the output is byte-exact
at 124 bytes. Kept verbatim otherwise: trimming a word to chase
the rounder number would cost either the six hours (the price
of the delay) or the witness button (the whole escalation), and
the brief ranks the fresh angle and the snap above brevity for
its own sake. 121 of 160 still reads in one breath.

Continuation check: re-ran the gate arithmetic in-session and
confirmed 121 characters / 124 output bytes, champion unchanged.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to 160
# characters, not only white space, one line, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: genuine late-reply excuse,
# fresh angle, single-breath snap, light plausibility,
# screenshotable. Drafting at 9 and losing six hours to the third
# ha is the genuine excuse and the fresh angle at once; "has now
# seen things" is the snap, and at 121 characters the line needs
# no setup, which is the stealable leg.
LATE_EXCUSE = (
    "Sorry — I drafted this at 9, then spent six hours deciding "
    "if 'haha' needed a third ha. The third ha has now seen things."
)


def validate_entry_line(line: str) -> str:
    """Return the line unchanged if it passes the sealed gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARACTERS <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; "
            f"gate allows {MIN_CHARACTERS}-{MAX_CHARACTERS}"
        )
    return line


def write_entry(line: str) -> None:
    """Write the validated line plus its trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate_entry_line(line) + "\n")


def main() -> None:
    write_entry(LATE_EXCUSE)


if __name__ == "__main__":
    main()
