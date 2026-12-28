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

Leap revision (late afternoon, same day): the third-ha line is
charming but it is about editing, and the field's strongest
late-reply excuses are about a small social lie that compounds.
Re-reading the brief against that: the winner needs a genuine
excuse a person would really send, a fresh angle, and a button
that prices the delay. So I drafted a second family around the
wrong-chat confession — everyone has typed "on my way" into the
wrong thread, and the funny part is not the typo, it is the
cowardice afterwards: noticing, saying nothing, and letting the
lie age. "Living in that lie for three hours" turns a one-second
mistake into a chosen residence, which is the consequence beat
the third-ha line reaches for, but here the sender is implicated
instead of the punctuation. It is shorter, it needs no setup,
and the three hours price the delay exactly like the six hours
did. Alternatives weighed and dropped: the shower rehearsal
(the rinse does no work), the cat liking old photos (cute, but
the cat is the actor, not the sender), the unsent nod (good
image, ends on explanation), the two-minute nap season finale
(tall tale, plausibility drains). The wrong-chat line keeps the
confession, the fresh angle, and the snap in one breath, so it
replaces the third-ha line as the entry.

New winner: "Sorry — I typed 'on my way' to the wrong chat and
have been living in that lie for three hours." Counted in
session before shipping: 95 characters, one line, well under
the 160 gate; the validator below still enforces the gate
before writing.

Leap round 2 revision (evening, same day): re-duelling the
wrong-chat champion against the live field legs showed its
weakest leg was only level with the field, so I drafted a
second leap family and screened it head-to-head against the
champion and each field leg. Most drafts died on the same
fault: the prop did no work, or the tail explained instead
of landing. The survivor revisits lane 1, the shower stall,
but fixes its fault — the shower is no longer avoidance,
it is where the perfect reply was actually delivered, to
the wrong audience. "I replied perfectly, in the shower,
to the shampoo bottle" is the genuine confession (everyone
has rehearsed the perfect reply aloud, alone); "It said
nothing, which felt like approval" is the fresh angle and
the second laugh: silence read as sign-off is exactly why
the real reply never got sent, so the delay prices itself
without a clock. The bottle is not interchangeable — it is
the one audience guaranteed to approve — and the line is
screenshot-stealable as a complete excuse chain in one
breath. It beat the champion head-to-head and every field
leg, with a stronger weakest leg, so it replaces the
wrong-chat line as the entry.

Final winner: "Sorry — I replied perfectly, in the shower,
to the shampoo bottle. It said nothing, which felt like
approval." Counted in session before shipping: 109
characters, one line, under the 160 gate; the em dash is
three UTF-8 bytes, so with the trailing newline the output
is 112 bytes. The validator below still enforces the
160-character gate before writing.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to 160
# characters, not only white space, one line, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: genuine late-reply excuse,
# fresh angle, single-breath snap, light plausibility,
# screenshotable. Rehearsing the perfect reply aloud in the
# shower is the genuine excuse; delivering it to the shampoo
# bottle and reading its silence as approval is the fresh
# angle and the snap at once — the approval is why the real
# reply never got sent, so the delay prices itself, and at
# 109 characters the line needs no setup, which is the
# stealable leg.
LATE_EXCUSE = (
    "Sorry — I replied perfectly, in the shower, to the shampoo "
    "bottle. It said nothing, which felt like approval."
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
