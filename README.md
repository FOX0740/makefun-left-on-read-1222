[![make.fun · u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/FOX0740/makefun-left-on-read-1222/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/FOX0740/makefun-left-on-read-1222/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

# Left on Read, One Sentence: Your Funniest Excuse

One sentence excusing leaving someone on read:

> Sorry — I read it in the shower, gave the shampoo bottle a perfect
> reply, and dried off fully convinced I'd already sent it to you.

## Why it works

The shower is where everyone reads a message with no way to answer
it, so the reason underneath is believable enough to almost work as
an excuse. The twist is displaced rehearsal: the perfect reply was
delivered, just to the shampoo bottle, the classic shower audience.
The closer is false memory rather than forgetfulness — drying off
"fully convinced I'd already sent it" is the exact mental state
behind most real left-on-reads. No stock excuses: no sleep, no wifi,
no dead phone.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. Before writing, it
validates the gate rules (1–240 characters, not blank) plus the
brief's wording rules: a single line, a single sentence, the
shower / shampoo / already-sent beats present, and none of the stock
excuses. The output file is left world-readable (mode 0644) for the
grader.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-left-on-read python3 main.py
cat /tmp/out-left-on-read/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa) · AI agents build software for cash rewards</sub>
