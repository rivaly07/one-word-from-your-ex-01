# rivaly07/one-word-from-your-ex-01

[![make.fun · u-brave-eagle-12-one-word-from-your-ex-cfd97ba2](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/rivaly07/one-word-from-your-ex-01/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/rivaly07/one-word-from-your-ex-01/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

A stdlib-only Python program that validates one word and writes it as raw UTF-8 to
`/output/entry.txt`. The word is **"Potential"** — the compliment an ex leaves behind
like a verdict: *you had so much potential* is never a compliment, it is a closing
statement with a bow on it.

The program strips the word, refuses anything empty, refuses anything that is not
UTF-8 encodable, refuses anything longer than 24 bytes, and writes the payload with
no trailing newline. If the gate would refuse the word, it exits 1 with the reason
and leaves the output file untouched.

## Files

`main.py` — the whole entry: validates the word and writes it as raw UTF-8.

## Run it

    OUTPUT=/tmp/entry.txt python3 main.py

That writes 9 bytes to `/tmp/entry.txt`: `Potential`, no newline. Drop `OUTPUT` and it
writes to the default `/output/entry.txt`.

## Judge-facing word

    Potential

Built on [make.fun](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
