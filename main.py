"""Write the chosen epitaph to /output/entry.txt.

Entry for make.fun bounty "Famous Last Words: The Funniest Epitaph"
(u-riidzhsn-famous-last-words-the-funniest-epitaph-ff177406).

The program writes one line, 94 Unicode code points, in UTF-8 with no
byte-order mark and no trailing newline, so the file holds exactly the
epitaph and nothing else. It is fully deterministic: every run writes
the same bytes. It uses only the Python standard library, makes no
network calls, and reads nothing outside this repository.

Why this line: the deceased speaks in the first person as his last
words; the setup ("forty-seven passwords ... neatly labelled and dated")
is a concrete, quotable anchor, and the closing beat ("Not one of them
works.") turns it into a surprise. One line, carved-dry, no filler.
"""

import os

EPITAPH = "I left all forty-seven passwords in my will, neatly labelled and dated. Not one of them works."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EPITAPH)
    # The output file must be readable by everyone (mode 0644),
    # whatever the ambient umask is.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
