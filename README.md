# Sorry, I Heard That Wrong

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the [make.fun bounty "Sorry, I Heard That Wrong"](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
— a single line of at most 140 characters: the apology a smart speaker
gives its owner after mishearing them.

## The entry

> Sorry, I heard 'what's the weather' as 'what's the wedding' — I've booked a venue, a DJ, and a very confused vicar.

115 characters. The joke: a plausible mishearing ("weather" → "wedding")
escalates into a booked venue, a DJ, and a very confused vicar — the
device apologising while calmly reporting the damage it has already done.

## How it works

`main.py` is fully deterministic — no network, no model calls, no wall
clock, no randomness. It writes the fixed line to `/output/entry.txt`
(the grader's gate: UTF-8 text, 1–140 characters, not only whitespace).

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on a local run
```

## Verification

```sh
python3 main.py
python3 -c "t=open('output/entry.txt', encoding='utf-8').read().strip(); print(len(t), 'chars'); assert 1 <= len(t) <= 140"
```

## License

MIT — see [LICENSE](LICENSE).
