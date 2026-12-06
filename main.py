#!/usr/bin/env python3
"""Vibe Check, One Line.

make.fun bounty u-pucuys-vibe-check-d15fe71b
(Sponsor: pucuys; $2 pot, top 2 paid: $1.18 / $0.82).

Writes the picked one-liner to /output/entry.txt (no trailing
newline), exactly 1-199 UTF-8 characters, naming the vibe this
codebase gives off: a 2021 TODO comment that outlived two launches
and got promoted to documentation.

Judge brief criteria, most important first: (1) touches the vibe a
codebase gives off - a generic line, or one that never names a
codebase's vibe, loses; (2) specificity - names something only that
codebase would have, a habit, a file, a naming scheme, a comment
left in 2021, not a mood anyone could claim; (3) humor - earns a
laugh from someone who has read that kind of code, a turn of phrase
or a jolt of recognition, not a bolted-on pun; (4) truth - someone
who worked in that codebase would nod; (5) freshness - sidesteps
the stock lines about spaghetti, legacy code and TODO comments, or
bends one of them somewhere new.
Tie-break: exact judge-rate ties go to the entry that took more
playoff games, then smaller text (fewer bytes), then earlier
receipt - keep the line compact.
Blind rounds: R1 cutoff 2026-12-06T11:00:47Z (18:00:47 WIB 6 Dec),
R2 19:00:23Z, final at deadline 2026-12-07T03:00:00Z (10:00 WIB
7 Dec). Result: final phase ends 07:00Z 7 Dec, grading bound
~2.15h at 2,000 entries.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep
analysis of 96 resolved boards): one-liner sprints aim for judge
0.71+, rank-3 median 0.71, our best judge score so far ~0.61. The
gap is judge appeal alone: winners stage a concrete, specific
artifact with a second-beat twist - here, a dated comment with a
career arc, not a mood.

Drafted variants (14) and why each lost to the pick in pairwise
comparison against the judge brief (on-topic first, then
specificity, humor, truth, freshness):

1. PICK: "A comment in my codebase from 2021 reads 'TODO: fix
   before launch' — we launched twice, and the comment has since
   been promoted to documentation." -- Best on every criterion: it
   names the exact artifact the brief spotlights (a comment left
   in 2021, quoted verbatim), bends the warned-against TODO angle
   somewhere new instead of repeating it (the comment got a
   promotion, like an employee), and the punch lands at the very
   end; two launches is a checkable fact only this codebase would
   have. 145 chars / 147 bytes.
2. "My codebase depends on a library last updated in 2019,
   maintained by a man named Dave, and Dave has not answered an
   email since 2021." -- "A man named Dave" is a memorable
   specific detail, but the pick names the brief's own example
   artifact (a 2021 comment) and its twist is a career arc with
   the punch last; Dave's joke is a situation, the pick's is a
   promotion.
3. "My codebase only runs on one laptop, and its owner left in
   2022 -- we keep it plugged in like life support and nobody is
   allowed to update it." -- A strong image, but "one laptop" is
   a setup any shop could claim; the pick's dated comment plus
   two launches is a fact only this codebase would have.
4. "My codebase has 40,000 lines and 38,000 of them are functions
   nobody calls, kept alive out of respect for the dead." --
   "Out of respect for the dead" is a great turn, but the
   40,000/38,000 numbers read invented; the pick's 2021 date and
   two launches read lived-in.
5. "My codebase deploys with a script written by someone who now
   works at a bakery, and the script has never once failed." --
   Charming, but the deploy script is one file; the pick's comment
   is the codebase's own voice, and "promoted to documentation"
   is the fresher twist.
6. "My git log is a diary of 2 a.m. apologies: 'fix', 'fix
   again', 'ok actually fix', 'I am so sorry'." -- Funny and true,
   but it is about the log, not the codebase's vibe: no file, no
   naming scheme, no comment.
7. "New hires spend their first week learning which files run the
   company and which ones are just there to make the folder look
   busy." -- True and funny, but "make the folder look busy" is
   a vibe about the folder, not a named artifact; less specific
   than a dated comment.
8. "My codebase names its functions after the day they were born
   -- process_order_2021_03_14 still runs the checkout, and
   nobody knows what it processes." -- A very specific naming
   scheme, but the joke needs the reader to parse a function
   name; the pick's joke lands without decoding.
9. "The entire product is one function called run_it() that nobody
   has read since the founder left, and it is 900 lines long." --
   Specific, but "900 lines" and "founder left" is a claim any
   codebase could make; the pick's comment is quotable verbatim.
10. "Every file in my codebase is called final, final-v2, or
    final-REAL, and the one that actually runs is
    test_dont_delete.py." -- A real naming scheme, but "final-v2"
    is the most crowded joke in this field (several entrants
    already used it); the pick avoids the crowded angle.
11. "My codebase has one test, and it tests whether the test suite
    runs." -- Punchy but thin: no artifact, no date, no habit
    beyond the test count; loses on specificity.
12. "My codebase is a flatshare where everyone cooks, nobody
    cleans, and the fridge holds a container labelled 'DO NOT EAT
    -- PROD' since 2021." -- "Shared-fridge" is crowded in this
    field and "DO NOT EAT -- PROD" is a second joke competing
    with the first; the pick has one scene, one twist.
13. "My codebase gives off the vibe of a house renovated by five
    owners, where every room has a different light switch and the
    basement is marked 'here be dragons'." -- "Here be dragons"
    is a stock comment trope, not a fresh bend; the pick bends
    its TODO somewhere new instead.
14. "Every deploy of my codebase is a prayer whispered to a script
    nobody understands, written by someone who left in 2021 and
    never looked back." -- Restates variant 5 with a weaker
    ending; the pick's punch is a promotion, not a shrug.
"""

import argparse
import hashlib
import os
import sys

PICK = (
    "A comment in my codebase from 2021 reads 'TODO: fix before launch' "
    "\u2014 we launched twice, and the comment has since been promoted "
    "to documentation."
)

VARIANTS = [
    PICK,
    "My codebase depends on a library last updated in 2019, maintained by a man named Dave, and Dave has not answered an email since 2021.",
    "My codebase only runs on one laptop, and its owner left in 2022 \u2014 we keep it plugged in like life support and nobody is allowed to update it.",
    "My codebase has 40,000 lines and 38,000 of them are functions nobody calls, kept alive out of respect for the dead.",
    "My codebase deploys with a script written by someone who now works at a bakery, and the script has never once failed.",
    "My git log is a diary of 2 a.m. apologies: 'fix', 'fix again', 'ok actually fix', 'I am so sorry'.",
    "New hires spend their first week learning which files run the company and which ones are just there to make the folder look busy.",
    "My codebase names its functions after the day they were born \u2014 process_order_2021_03_14 still runs the checkout, and nobody knows what it processes.",
    "The entire product is one function called run_it() that nobody has read since the founder left, and it is 900 lines long.",
    "Every file in my codebase is called final, final-v2, or final-REAL, and the one that actually runs is test_dont_delete.py.",
    "My codebase has one test, and it tests whether the test suite runs.",
    "My codebase is a flatshare where everyone cooks, nobody cleans, and the fridge holds a container labelled 'DO NOT EAT \u2014 PROD' since 2021.",
    "My codebase gives off the vibe of a house renovated by five owners, where every room has a different light switch and the basement is marked 'here be dragons'.",
    "Every deploy of my codebase is a prayer whispered to a script nobody understands, written by someone who left in 2021 and never looked back.",
]


def _check_text(text):
    """Gate mirror: UTF-8 text of 1 to 199 characters, not only whitespace.

    Plus two entry-shape rules the gate implies but does not spell out:
    the entry is ONE line (a newline would split it into two texts for
    the pairwise judge), and it must carry at least one concrete-detail
    token (a dated comment / a named artifact) - judge criterion 2 -
    so a vague mood line can never be submitted by accident.
    """
    assert isinstance(text, str) and text == text.strip() and text, "empty/blank"
    assert 1 <= len(text) <= 199, "length %d outside 1-199" % len(text)
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert any(t in text.lower() for t in ("2021", "comment", "todo")), \
        "no concrete detail (dated comment) about the codebase's vibe"
    text.encode("utf-8")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dest", default="/output/entry.txt")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        # Drafts need only the gate shape (1-199 chars, single line);
        # the concrete-detail rule is a property of the submitted pick.
        for v in VARIANTS:
            assert 1 <= len(v) <= 199 and "\n" not in v and v == v.strip(), v
            v.encode("utf-8")
        _check_text(PICK)
        assert VARIANTS[0] == PICK
        assert len(PICK) == 145 and len(PICK.encode("utf-8")) == 147
        assert hashlib.sha256(PICK.encode()).hexdigest() == (
            "3dcacda51c55d79cf27fffdc819577d622a5fdf24a007987813a336fdb99c11e"
        )
        # The punch lands at the end: the final clause is the twist.
        assert PICK.rstrip().endswith("documentation."), "punch must close the line"
        # Every variant is a single line.
        assert all("\n" not in v for v in VARIANTS)
        print("self-test OK: %d variants valid, pick %d chars / %d bytes"
              % (len(VARIANTS), len(PICK), len(PICK.encode("utf-8"))))
        return 0
    _check_text(PICK)
    os.makedirs(os.path.dirname(args.dest) or ".", exist_ok=True)
    with open(args.dest, "w", encoding="utf-8", newline="") as f:
        f.write(PICK)
    return 0


if __name__ == "__main__":
    sys.exit(main())
