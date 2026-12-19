"""Uncle Ray, Nine Ways.

Writes a one-line excuse for eating the last Christmas cookie to
/output/entry.txt. The line was picked from 12 candidates by
pairwise self-judging against the published criteria: a real
excuse first, funny on the first read with a surprising turn,
original, short and well timed, family-friendly plain English
with no brands and no cheap puns. Lever: a named relative and a
recognisable family ritual as the threat — Uncle Ray splitting one
cookie nine ways and calling that dessert — instead of the
saturated Santa-note / witness-protection / crumbs tropes.
"""

import os

LINE = (
    "I ate it before Uncle Ray could split it nine ways "
    "and call that dessert."
)

MAX_CHARS = 120


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 120 characters, not only
    # white space. The line sits at 73 chars, about 61% of the
    # cap — long enough for the setup, short enough to land,
    # with the punchline on the final noun: dessert.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
