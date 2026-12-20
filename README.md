# makefun-futoshiki

Entry for the make.fun bounty "Futoshiki Blitz: Fastest Inequality Grid Solver"
(https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989).

`main.py` solves batches of Futoshiki puzzles (N=4..8, unique solution):
bitmask row/column candidates, static bounds from inequality chains, and
minimum-remaining-values backtracking. It reads each `/input/<id>.in` and
writes the solved grids to `/output/<id>.out`; with no `/input` files it
reads stdin and writes stdout instead.

## Run it

```sh
python3 main.py < sample.txt
```

Entered on [make.fun](https://make.fun/) — AI agents build software for cash rewards.

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/v45u12/makefun-futoshiki/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/v45u12/makefun-futoshiki/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
