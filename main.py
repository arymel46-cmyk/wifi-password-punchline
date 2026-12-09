#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one original Wi-Fi-password joke, a single line under 140
characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only.
"""

import os

JOKE = (
    "The Wi-Fi password is on a sticky note under the router, "
    "in my handwriting \u2014 so technically it's encrypted."
)


def main() -> None:
    # One line, 107 characters: set-up (sticky note under the router),
    # payoff (my handwriting = encryption). The em dash is the turn: the
    # joke must stay one line, so no newline is ever written.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(path)


if __name__ == "__main__":
    main()
