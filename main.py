"""One line: the worst advice I ever actually followed (max 140 chars, one line).

Candidates drafted and hand-scored (scene / voice / twist, each 0-5):
1. "'Just wing it,' said my driving instructor, right before I parallel-parked
   into a parked car."  scene 5, voice 4, twist 3 -- parked car is generic.
2. "'Never go to bed angry,' so we stayed up till 4 a.m. and found three new
   things to be angry about."  scene 4, voice 4, twist 4 -- strong runner-up.
3. "'Sleep on it,' my boss said, so I napped through the deadline and woke up
   unemployed but well-rested."  scene 4, voice 4, twist 3.
4. "'Say yes to everything' -- I now own a timeshare, a boat share, and a
   shift at my mentor's brother's car wash."  scene 4, voice 3, twist 4.
5. "'Honesty is the best policy,' I said, telling my sister-in-law her
   meatloaf tasted like a shoe, at her table."  scene 5, voice 3, twist 3.
6. "'Dress for the job you want,' so I wore a wedding dress to my divorce
   hearing."  scene 3, voice 3, twist 4 -- advice link is a stretch.
7. "'Invest in what you know,' so my savings are now entirely in gas-station
   hot dogs."  scene 3, voice 4, twist 3.
8. "'Just ask, worst they can say is no' -- they said no, then yes, then
   fired me."  scene 2, voice 3, twist 2 -- muddled.

Winner: #1 sharpened -- the instructor sitting beside me, and the car I hit
being his own, puts the damage and the twist in the last three words.
Revision: cut "from the passenger seat" (the instructor's seat is implied)
and spent the saved characters on a second hit -- reversing into the same
car again -- so the cost doubles and "again" lands the final twist.
"""

import os

LINE = (
    "\"Just wing it,\" said my driving instructor, right before I "
    "parallel-parked into his own car, then reversed into it again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
