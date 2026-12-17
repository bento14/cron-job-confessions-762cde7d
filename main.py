"""Write the one-line cron job confession to /output/entry.txt.

v2 (copywriter 25 candidates + eval-frameworks sliced C1-C5
head-to-head gate): winner #6 beat v1 on C1/C2/C3/C5, tied C4.
Denial-excuse voice, confirmation-loop machine logic, concrete
1 + 43,199 split of the 43,200-minute flood, punchline number
last. 5-pass edit cut actually/only/then/another.
Revision note: denial opens, confession follows, and the
largest figure is saved for the final three words.
Gate is UTF-8 1-140 chars; this line sits well inside it.
"""
import os

ENTRY = (
    "I didn't run it 43,200 times. "
    "I ran it once and confirmed it 43,199 times."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
