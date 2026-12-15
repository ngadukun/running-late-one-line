"""One excuse for running late, built to be repeated the same day.

No traffic, no oversleeping, no broken alarm: the delay is a matter of
principle between the driver and a machine with an attitude problem.
"""

import os

APOLOGY = "Sorry I'm late."
INCIDENT = (
    "My GPS said 'recalculating' in a tone I didn't appreciate, "
    "so we pulled over to talk about respect"
)


def excuse():
    return APOLOGY + " " + INCIDENT + "."


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse())


if __name__ == "__main__":
    main()
