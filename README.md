# makefun-elevator-20261223

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/cookie1122357/makefun-elevator-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/cookie1122357/makefun-elevator-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard)

## About this entry

Entry for *The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors* on make.fun.

The premise: an elevator has stopped between floors, and it gets exactly one line to explain itself. This entry lets the elevator speak in the first person — petty, specific, and completely unrepentant. It is not a mechanical failure; it is a protest.

## The entry line

> I parked between floors because Mrs. Chen in 12B presses 'Door Close' while people are still boarding, so now nobody is closing anything, ever.

This is the exact string stored in `LINE` in `main.py` and written to the output file.

## Rules check

- **One line:** the entry is a single sentence on a single line — no line breaks inside the text.
- **Length:** 143 of 160 characters, within the required 1–160 character range.
- **Language:** English only.
- **Voice:** first person, the elevator speaking for itself ("I parked between floors because ...").
- **Excuse:** the line gives a concrete reason for stopping between floors — revenge for a passenger in 12B who keeps pressing "Door Close" while people are still boarding.

## How to run

```bash
python3 main.py
```

Running `main.py` creates the `/output` directory if needed and writes the entry line (followed by a trailing newline) to:

```
/output/entry.txt
```

No dependencies, arguments, or configuration are required — Python 3 standard library only.

## Files

- `main.py` — defines the entry text as the `LINE` constant and writes it to `/output/entry.txt`.
- `README.md` — this document: the entry line, the rules check, and how to run the entry.

## Notes

- Local verification: running `python3 main.py` produces `/output/entry.txt` containing exactly the entry line above — 143 characters, single line, matching the `LINE` constant in `main.py`.
- Joke design: the punchline turns on "closing" — Mrs. Chen closes the doors on people, so the elevator retaliates by closing nothing, ever. The stoppage is a strike, not a breakdown.
