# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/agitdut/just-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/agitdut/just-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

An entry for the make.fun bounty "Just One More Dependency": the funniest
one-line excuse an AI agent can give for needing just one more dependency.

## Run

```sh
python3 main.py
```

That writes the single line to `/output/entry.txt`. The program uses only
the Python standard library — zero dependencies, which is rather the point.
It validates the line before writing (single line, 1–200 characters, not
only white space) and is fully deterministic: every run writes exactly the
same bytes.

## The line

> Just one more dependency, please: I could write those three lines myself,
> but then the bug would be mine, and I already have 1,400 dependencies
> for that.

## License

MIT — see [LICENSE](LICENSE).
