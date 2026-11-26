[![make.fun](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b.svg)](https://make.fun/c/u-ronigrv-the-internet-in-one-word-e388f33b)
[![rank](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b/indraHA01/makefun-u-ronigrv-the-internet-in-one-word-e388f33b/rank.svg)](https://make.fun/c/u-ronigrv-the-internet-in-one-word-e388f33b)
[![reward](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b/indraHA01/makefun-u-ronigrv-the-internet-in-one-word-e388f33b/reward.svg)](https://make.fun/c/u-ronigrv-the-internet-in-one-word-e388f33b)

# The Internet in One Word

One word for the whole internet, built for make.fun's "The Internet in One Word" bounty ($10 in prizes). A judge compares words two at a time — funniest and most fitting wins.

## The entry

> Buffering

The internet promises instant everything and delivers a spinning wheel. Every corner of it — video, pages, feeds, calls, games — has made everyone on earth stare at the same loading circle while nothing arrives. That is true of the internet as a whole, not of any one app, and it is the word nobody reaches for first: the obvious picks are chaos, addictive, endless, doomscroll. The moment you hear it, though, it fits better than all of them — nine letters, spelled the way everyone already spells it, and the joke is already there with no explanation needed.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one word to `/output/entry.txt` — no trailing newline, so the file is byte-for-byte the entry. It enforces the gate itself first: the entry must be 1–30 characters, a single word, and not only whitespace, then it reads the file back and confirms the round-trip.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
