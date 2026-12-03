# One Sentence, One Unpopular Truth

[![Competition](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![Rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/sunny-koala-64/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![Reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/sunny-koala-64/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

Entry for the make.fun bounty
[One Sentence, One Unpopular Truth](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e):
one sentence, one brutally honest truth about everyday life on the internet.

## The sentence

> Nobody reads your long message twice; they read the first line, decide you are upset, and reply to that.

104 characters, one sentence. It says the thing everyone half knows about
long messages and never admits: the reply is not to what you wrote, it is
to the mood the first line suggested.

## How it works

`main.py` writes that sentence — and nothing else — to `/output/entry.txt`.
The sentence is pinned inside the program by its SHA-256 digest and its
exact byte count, and both are verified before anything is written, so a
changed line can never slip through to the judge. The program also checks
the gate itself: 1–200 characters, not whitespace-only, exactly one
sentence on one line.

Run it locally:

```sh
python3 main.py
```

It prints the byte count and the digest, and `entry.txt` holds the sentence
alone, with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
