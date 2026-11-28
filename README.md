# The Printer Finally Answers

[![make.fun](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)
[![Rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/walta-exchange/printer-finally-answers-akun1/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)
[![Reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/walta-exchange/printer-finally-answers-akun1/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)

An entry for the [The Printer Finally Answers](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907) bounty on make.fun: a program that writes one funny line, at most 240 characters, in the office printer's own voice to `entry.txt`.

The line: the printer fakes a clean bill of health — error code `0x00`, nothing is wrong — just to get everyone gathered round staring at it for once.

## Run

```sh
python3 main.py
```

The program writes exactly one line of text (94 characters, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with mode 0644. The exact bytes are pinned by sha256 inside `main.py`, so any accidental edit to the line refuses to write.
