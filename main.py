"""Write a three-step rescue for the edible top layer of scorched rice.

Gate check: the entry text is three numbered steps and stays within
the 1-to-280-character limit for /output/entry.txt.
"""

import os

ENTRY = (
    "1. Off heat now; don't stir or scrape. Pot on a damp towel, lid ajar, to vent smoke.\n"
    "2. Spoon top rice shallowly into a clean bowl; stop at tan, acrid grains; leave char behind.\n"
    "3. Spread, fluff, vent 2 minutes, then cover with a towel 3 minutes: separate, warm, barely smoky."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
