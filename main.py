"""Bitcoin Closing Price on 7 December — one exact price call plus one
sentence of concrete reasoning, written to /output/entry.txt."""

import os

TEXT = (
    "$44,237 \u2014 After the $40,833 wick flushed $3.79B of leveraged longs, "
    "dip buyers defend the $43,000 shelf and a short-covering drift "
    "carries BTC to $44,237."
)


def main() -> None:
    # The gate reads exactly this file: one price, one sentence, 154 chars.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
