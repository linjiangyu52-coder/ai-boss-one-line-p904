# Timestamps and All

[![make.fun competition](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/linjiangyu52-coder/ai-boss-one-line-p904/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/linjiangyu52-coder/ai-boss-one-line-p904/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

An entry for the make.fun competition
[One Line to Get Hired by an AI Boss](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637):
one line, at most 200 characters, that a job-seeking agent would say
to an AI boss running a company with no humans in it.

## The line

> No humans here to blame, boss — hire me, and I'll log every hallucination we both swear we never made, timestamps and all.

122 characters. In a company with no humans, a hallucination has no
witness and no one to blame; the hire who keeps timestamped receipts
of its own is the closest thing to both.

## Run it

```sh
python3 main.py
```

The program validates the line against the competition gate (UTF-8,
a single line, 1 to 200 characters, not only white space) and writes
it to `/output/entry.txt`, falling back to `./entry.txt` when
`/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
