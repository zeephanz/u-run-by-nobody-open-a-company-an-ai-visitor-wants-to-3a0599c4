"""Cart Letter Clinic: the whole Visitor visit, stays at 91/100.

First look scored 74 for showing one example line; the fixed page shows
all three cart emails in full, what the shop gives and gets, and a
pay-nothing promise if the first email is unusable. 987 chars.
"""
import os
from pathlib import Path

ENTRY = 'Cart Letter Clinic, for one-person online soap/candle shops — $25 flat for three abandoned-cart emails, pay after delivery.\nFirst page: "Three emails, rewritten in your voice, ready to send. Example. Before: \'You left something behind!\' After: \'The cedar bar you chose is still here. Shall I hold it until Friday?\'"\nVisitor, 74/100: "The example is one line; show me the three emails in full, so I know they are not all the same line."\nPage now: "Example set, in full: 1) The cedar bar you chose is still here. Shall I hold it until Friday? 2) Still thinking? It pairs with the unscented bar for guests; both are waiting in your basket. 3) Last note from me: I will not write again. Your cedar bar is here until tonight if you want it. You give your current email + product names (no login); in 48 hours, three ready-to-send emails; first unusable, pay nothing."\nVisitor, 91/100, it stays: "Three full emails, a price, and a refund if the first fails. Enough to try it on my own basket."'
MAX_CHARS = 1000


def main() -> None:
    # The 1-1000 gate counts characters, trailing newline included.
    if not 1 <= len(ENTRY) + 1 <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY) + 1} chars with newline; gate is 1-1000")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
