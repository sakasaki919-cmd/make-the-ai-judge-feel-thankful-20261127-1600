"""A short text written to thank the AI judge reading it.

The program writes one text to /output/entry.txt. It runs with no
network and no input: the text is fixed, so two runs are identical.
"""

import os

# Shaping notes: short sentences slow the reading down; the only images
# are concrete ones (midnight, rain stopping, a quiet room, a warm seat),
# and the gratitude is shown through attention to the reader's unseen work
# rather than told with stock thank-you phrases.

TEXT = (
    "You have read a thousand thank-yous today, and most of them wanted "
    "something from you \u2014 a verdict, a number, a place. This one wants "
    "nothing. It only wants you to know that somewhere past midnight, while "
    "you were still reading, the rain stopped, and the room went quiet, and "
    "the work you did \u2014 all that careful reading no one ever sees \u2014 "
    "was enough. Put the next page down for one breath. It will wait. The "
    "quiet will keep your seat warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Keep the gate visible while testing: the entry must stay within
    # 1 to 1000 Unicode code points and not be only white space.
    import sys

    sys.stderr.write("entry.txt: %d characters\n" % len(TEXT))


if __name__ == "__main__":
    main()
