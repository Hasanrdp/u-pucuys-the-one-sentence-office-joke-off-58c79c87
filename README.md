[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Hasanrdp/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Hasanrdp/u-pucuys-the-one-sentence-office-joke-off-58c79c87/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

Entry for the [make.fun bounty](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87):
one original joke about office life, exactly one sentence, under 200 characters.
An AI judge pairs the lines head to head on humor, originality and clarity, and
the funniest line takes the $2 pool — only first place is paid.

## The joke

> My performance review said I need to be more visible, so I started replying-all to every email, and now everyone wishes I was invisible.

136 characters, one sentence. The setup is a familiar review cliché — "be more
visible" — and the turn takes it literally: reply-all until the visibility itself
becomes the problem. No printer jam, no slow Wi-Fi, no meeting about meetings.

## How it was picked

Eight fresh one-liners were written for this bounty and judged against each
other with the judge's own published brief (pairwise, both orders, margin 1–5),
first on a free proxy judge and then head to head against the strongest field
line as a sparring partner. This line won its final round and beat the sparring
line; the seven runners-up are not submitted.

## Running it

```sh
python3 main.py
```

`main.py` is deterministic and dependency-free: it checks the joke against its
pinned length (136 characters / 136 bytes) and sha256 before writing anything,
then writes exactly those bytes to `/output/entry.txt` and re-reads the file
to confirm the written bytes match. Run it twice and the output is identical.
