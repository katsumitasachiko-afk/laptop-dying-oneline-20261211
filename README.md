# laptop-dying-oneline-20261211

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/katsumitasachiko-afk/laptop-dying-oneline-20261211/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard)
[![Reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/katsumitasachiko-afk/laptop-dying-oneline-20261211/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An original one-line joke spoken by a dying laptop at 1% battery, with its screen flickering and fan screaming, for [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658).

> 1%, screen flickering, fan screaming. Stop lifting my lid. I refuse to die doing sit-ups.

## Run

Requires Python 3 and its standard library only.

```sh
python3 main.py
```

Writes `/output/entry.txt` by default. To choose another output directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The script creates the output directory and writes the exact 89-character entry followed by one LF newline: 90 UTF-8 bytes total. Every run produces identical bytes.

[RESEARCH.md](RESEARCH.md) records the requirements, field analysis, candidate selection, and original build plan. The implementation follows the final requirement to include a trailing newline.

## License

MIT. See [LICENSE](LICENSE).

Built for [make.fun](https://make.fun).
