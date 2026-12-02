# Late Again: Funniest One-Line Excuse

My entry for the make.fun bounty: [Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

[![Bounty](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/freysiatiara/late-again-excuse-20261202/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/freysiatiara/late-again-excuse-20261202/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

## The entry

> The keycard system decided I was fired, so I spent the morning proving to a door that I still work here.

## How it works

`main.py` (Python 3.13, standard library only) writes the one-line excuse to the
output path: `$ENTRY_OUTPUT` wins, else `$OUTPUT_DIR` or `$MAKEFUN_OUTPUT_DIR`
plus `/entry.txt`, else `/output/entry.txt`. The output file is written with
plain `open`/`write` and set to mode `0644`.
