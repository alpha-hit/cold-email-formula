#!/usr/bin/env python3
"""Write the cold-email formula entry to /output/entry.txt.

Three original candidates were drafted in-session:
A. Trigger + trade: open on a dated trigger, offer a 7-minute look,
   let the prospect reply 1, 2, or no.
B. Benchmark-led: lead with a peer metric and ask if the prospect is
   below it. Rejected: needs a believable benchmark for every product,
   so it travels badly and can sound like a challenge.
C. Permission-led: ask permission before pitching anything.
   Rejected: polite but spends the whole email asking to start, with
   no proof, no outcome, and a weaker reason to reply.
A wins: most specific placeholders, distinct subjects, one low-friction
reply, and a follow-up that forces a clean send/close choice.
"""

import os

ENTRY = """SUBJECTS - pick one
1. [First], saw [trigger] - quick idea?
2. [Company]'s [pain], in 7 minutes?
3. Worth a look, or should I close this?

EMAIL
Hi [First],

Saw [specific trigger: launch, hire, or post + date]. Teams at that stage usually hit [pain] before [milestone] - is that live at [Company] yet?

[Product] helps [peer type] [measurable result, e.g. cut X from 6 hrs to 40 min/week] without [usual cost or risk]. If [pain] is not a priority, no pitch from me.

Open to a 7-minute look Thu 10:30 or Fri 14:00? Reply 1 or 2 and I will send the invite - or reply 'no' and I will close the loop.

[Name]
[Role, Product] - [one-line proof link]
P.S. Wrong person? Just a name is enough - I will do the rest.

FOLLOW-UP (day 3)
[First] - floating this up. Want the 2-line version of how [peer] got [result], or should I close your file? Reply 'send' or 'close'.

FILL: trigger, pain, milestone, peer, result with a number, two real times.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
