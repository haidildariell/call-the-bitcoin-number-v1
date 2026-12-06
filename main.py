"""Call the Bitcoin number: price at 00:00 UTC 8 December 2026.

Writes the single price call plus one reason sentence to
/output/entry.txt. Deterministic, standard library only, no network,
no external file reads, no randomness.
"""

PRICE_CALL = "$46,150"
REASON = (
    "RSI 14-hari 12,6, terendah sejak November 2018, memicu "
    "short-covering yang mendorong harga menembus resistance "
    "$45.884 setelah low $40.833 pada 5 Desember."
)


def build_entry():
    return PRICE_CALL + " \u2014 " + REASON


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry("/output/entry.txt", build_entry())


if __name__ == "__main__":
    main()
