"""Write the one-line cron job confession to /output/entry.txt.

Second editing pass (copywriter 5-pass): cut really/the job/
about/all inside, em dash pause, punchline timeframe last.
Draft 119 -> final 77 chars; gate is UTF-8 1-140 chars.
43,200 is the minutes in a 30-day month: every minute instead
of monthly is 43,200 months' worth of runs in one month.
"""
import os

ENTRY = (
    "In my defense, I did run it monthly \u2014 "
    "43,200 months' worth in a single month."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
