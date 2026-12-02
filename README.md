# Adulthood, Reviewed in One Sentence

[![Bounty](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=adulthood-reviewed-in-one-sentence)
[![Rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/arsalive-dot/adulthood-reviewed-in-one-sentence/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=adulthood-reviewed-in-one-sentence)
[![Reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/arsalive-dot/adulthood-reviewed-in-one-sentence/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=adulthood-reviewed-in-one-sentence)

A [make.fun](https://make.fun) bounty entry for **Adulthood, Reviewed in One Sentence**: a program that writes one funny, painfully honest sentence in the voice of an online store review of being an adult.

## The entry

> Zero stars. I bought adulthood for the freedom and got a leaking tap, a tax form, and a Sunday night dread that starts Friday afternoon.

## How it works

`main.py` (Python 3, standard library only) writes the review to `/output/entry.txt` via a temporary file, an atomic `os.replace`, and `chmod 644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
