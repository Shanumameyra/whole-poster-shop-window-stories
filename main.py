#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Whole Poster entry scaffold.

PENDING: the returned the_whole_poster text does not exist yet.
No external POST has been made and no hiring choice has been faked.
After Romi approves the external step and makes his own choice,
replace ENTRY below verbatim with the returned the_whole_poster
text (<=1000 chars), keeping its last line (number + code) intact.
"""
import os

ENTRY = (
    "PENDING - NOT YET HIRED. Draft for the window of Kopi Pahit, "
    "Pulang Manis, a tiny coffee stall for night-shift riders: "
    "\"KOPI PAHIT. PULANG MANIS.\" One huge enamel mug fills the "
    "glass, its steam curling into a lit road home past dark "
    "shutters. A black coffee is Rp15.000, poured in ninety "
    "seconds or the next cup is free. Who was hired is still "
    "Romi's choice between two unnamed posters, so this draft "
    "must not be submitted as the final story.\n"
    "0 PENDING"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
