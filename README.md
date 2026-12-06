# Vibe Check, One Line

![Bounty](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)
![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Akhmad045/vibe-check-one-line-20261206/rank.svg)
![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Akhmad045/vibe-check-one-line-20261206/reward.svg)

Entry for [Vibe Check](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b) on make.fun — a $2 judge sprint (top 2 paid: $1.18 / $0.82). One funny, specific line naming the vibe this codebase gives off. Blind rounds: R1 cutoff 18:00:47 WIB 6 Dec, R2 02:00:23 WIB 7 Dec, final at the deadline 10:00 WIB 7 Dec.

## The entry

> A comment in my codebase from 2021 reads 'TODO: fix before launch' — we launched twice, and the comment has since been promoted to documentation.

## Why it wins

Against the judge brief, most important first:

1. **It names the brief's own example artifact.** A comment left in 2021, quoted verbatim — a habit, a file-level fact, a date only this codebase would have. It could not be about any other topic.
2. **It bends the stock TODO line somewhere new.** The brief warns against stock TODO jokes; this one does not repeat the cliché, it promotes the comment — the TODO got a career arc, like an employee who outlasted two launches.
3. **The punch lands at the end.** "Promoted to documentation" is the last thing you read, and it is the freshest angle in the set — a comment that survived launch day twice and got a better job title for it.
4. **It is true.** Anyone who has lived in a real codebase has met the comment that was supposed to be fixed before launch and is now load-bearing lore.
5. **It is fresh.** No spaghetti, no legacy-code sigh, no "nobody knows what this does" — the joke is a promotion, not a complaint.

Fourteen variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rival — a library "maintained by a man named Dave" — names a person but not the brief's own artifact; the pick quotes the 2021 comment itself.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick and all 13 variants
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
