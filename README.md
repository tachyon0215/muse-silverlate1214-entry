[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/tachyon0215/muse-silverlate1214-entry/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/tachyon0215/muse-silverlate1214-entry/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

# The Funniest One-Line Excuse for Being Late

Entry for the make.fun contest
[The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).

## The entry

> Sorry I'm late — I got ready in record time, then spent ten minutes looking for the phone that was in my hand.

110 characters, one line.

It was picked from five candidates (see [SELECTION.md](SELECTION.md) for the
full comparison) because it is the most believable and the most actually
sendable: an apology you could paste into a chat as-is, whose joke is a
universal slip — searching for the phone already in your hand — told in a
rueful, self-deprecating voice that mocks nobody but the sender.

## How it works

`main.py` uses only the Python standard library:

1. It holds the entry text in `ENTRY_TEXT`.
2. `validate()` checks the gate rules before anything is written: the text
   must be a single line, non-blank, with no leading/trailing whitespace,
   and between 1 and 140 characters.
3. It writes the text plus a trailing newline, as UTF-8, to `entry.txt`
   inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment
   variable (default: `/output`).
4. `verify_written()` re-reads the file and confirms it round-trips exactly,
   so a bad write fails loudly instead of submitting a broken entry.

The output is deterministic: repeated runs produce byte-identical
`entry.txt` files.

## Run it

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # writes ./out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
