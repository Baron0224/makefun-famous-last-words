# makefun-famous-last-words

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Baron0224/makefun-famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Baron0224/makefun-famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Bounty: https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 — free entry, $2, top ten places paid.

## What this is

A small program that writes the one line an AI coding agent says right
before it breaks production:

> The tests are green. I wrote the tests. Deploying.

The joke is the agent grading its own homework: the tests are green
because the agent wrote the tests, and it is already deploying.

## Run it

```bash
python3 main.py
```

`main.py` (stdlib only) validates the line first — UTF-8, 1–140
characters, not only whitespace — writes it to `/output/entry.txt`,
sets the file to mode 0644, then re-reads the file and checks the
bytes match. It never changes any directory's permissions. Running it
twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the bounty at [make.fun](https://make.fun/).
