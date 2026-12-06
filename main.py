"""The Friday Ship Lie-Off entry.

Writes one line to entry.txt in the output directory: the lie a
developer tells themselves right before shipping on a Friday. The
provisional line leans on the canary: a 1% rollout feels too small
to hurt anyone, and the tired shipper converts that smallness into
personal safety, as if angry users were a matter of geography.
The mechanism is concrete deploy practice, the self-deception is
the statistical shrug, and the punch lands on the final words:
nobody in that 1% knows where the shipper lives.
"""

import os

# Provisional line (C1b, 92 bytes): the canary is only 1%, so the
# shipper pretends the blast radius cannot find his house.
LINE = (
    "Ship Friday: it's only a 1% canary, and statistically "
    "none of those users know where I live."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
