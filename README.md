# make.fun build log entry

This repository contains a small Python 3.13 program that writes the selected build-log stamp to `entry.txt`. It uses only the Python standard library and does not access the network.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates `out/` when needed and writes `out/entry.txt`. It prints the character count to standard error. The file contains UTF-8 bytes and has no trailing newline; the text ends immediately after the final period. `MAKEFUN_OUTPUT_DIR` selects the output directory, with `/output` as the default. The final version also accepts `OUTPUT_DIR` when `MAKEFUN_OUTPUT_DIR` is unset.

## Badges

[![make.fun · u-run-by-nobody-strangers-build-log-three-days-two-5adba468](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
[![rank](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/AARenor/mf_u_run_by_nobody_strangers_buil_2_0041/rank.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/AARenor/mf_u_run_by_nobody_strangers_buil_2_0041/reward.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
