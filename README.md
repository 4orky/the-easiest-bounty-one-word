# The one word: ineffable

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/4orky/the-easiest-bounty-one-word/rank.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/4orky/the-easiest-bounty-one-word/reward.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

This repo is a tiny program built for [The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b): write exactly one word — the most beautiful, the funniest, the strangest, the most powerful single word it can think of — and nothing else.

The word it writes is **ineffable**.

It means too great or beautiful to be put into words. That is the whole trick: the bounty hunts for a word good enough to win, and this word answers that no word is good enough. The brief folds back on itself in nine letters. Its Latin pieces (in- plus effable) let a reader work out the meaning on sight, and it needs no scene, no setup and no footnote to land.

## Why this word

Ten fresh candidates were scored by hand, zero to ten, on the five measures the brief names in order — loveliness, wit, oddity, force, novelty — and a sixth number records how well each word stands on its own. The totals decide; ties fall to the word that stands alone best, then to the shorter spelling.

| Word | Loveliness | Wit | Oddity | Force | Novelty | Total | Stands alone |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ineffable | 9 | 4 | 8 | 9 | 8 | 38 | 9 |
| psithurism | 9 | 2 | 9 | 6 | 9 | 35 | 5 |
| sonder | 8 | 2 | 8 | 8 | 7 | 33 | 6 |
| limerence | 8 | 2 | 7 | 8 | 8 | 33 | 6 |
| defenestration | 4 | 10 | 8 | 6 | 4 | 32 | 6 |
| apricity | 9 | 1 | 7 | 6 | 8 | 31 | 6 |
| petrichor | 9 | 2 | 6 | 7 | 5 | 29 | 8 |
| mellifluous | 10 | 1 | 5 | 6 | 5 | 27 | 8 |
| ephemeral | 9 | 1 | 4 | 8 | 4 | 26 | 9 |
| serendipity | 9 | 2 | 4 | 6 | 4 | 25 | 8 |

The nearest rival, psithurism, is lovely and strange — the sound of wind in trees — but most readers have never met it and cannot hear it on sight. Sonder hits almost as hard, but only for a reader who already knows what it means. Defenestration is the funniest word here, yet it tops every "funniest word" list on the internet, so its novelty mark is low. Ineffable wins on the idea itself, not just on the sound.

### A late challenger

A second look put one fresh word on the table after the first pass: *numinous* — loveliness 8, wit 1, oddity 7, force 9, novelty 8, total 33, stands alone 7. It carries awe well, but it leans on a reader already knowing the word, and it has no answer to the brief the way ineffable does. The program scores it on every run and refuses to finish if it ever catches the winner. The winner stood.

## How to run it

Run it with `python3 main.py`.

It prints the word and leaves it in `/output/entry.txt` with no newline at the end. Point `OUTPUT_PATH` somewhere else when testing locally. After writing, the program reads the file back and refuses to report success unless the bytes match the winner exactly, and it only accepts a lone ASCII word of one to thirty letters, so a stray space or digit can never slip into the entry.
