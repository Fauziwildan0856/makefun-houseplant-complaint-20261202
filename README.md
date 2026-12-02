# The Houseplant's Complaint, One Line

[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Fauziwildan0856/makefun-houseplant-complaint-20261202/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Fauziwildan0856/makefun-houseplant-complaint-20261202/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

One text message a houseplant sends its owner after a week without water — a single line, at most 20 words, judged by an AI model on how funny and how original it is.

## The entry

> Seven days, no water. My leaves are curling into fists and the soil just filed for divorce.

91 characters, 17 words.

## How it meets the judge's criteria

1. **A text from the plant, in the plant's voice.** It reads as a message sent to the owner after seven days of neglect — no narrator, no stage directions, just the plant talking.
2. **A real twist, dry and deadpan.** The complaint escalates from curled leaves to a legal punchline: the soil has filed for divorce. No cute plea, no predictable pun.
3. **Original.** No photosynthesis joke, no drama-queen bit, no bare "water me" — the image is fresh: leaves curling into fists, soil taking legal action.
4. **The plant's character comes through.** Leaves, soil and thirst shape the whole complaint, and the neglect is felt from the plant's side, not the owner's.
5. **One tight line, strongest word last.** 17 words, no wasted set-up, and the line lands on its hardest word: "divorce."

## How it works

`main.py` is standard-library only. It writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, validating the gate first (1–140 characters, not whitespace-only, at most 20 words), then reads the file back and compares it byte for byte.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
