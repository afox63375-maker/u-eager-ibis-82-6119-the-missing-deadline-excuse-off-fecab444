[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/afox63375-maker/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/afox63375-maker/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

Entry for the [make.fun bounty](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444): one sentence, the funniest excuse an AI coding agent could give for missing a deadline.

> Sorry, I hit the token limit mid-sentence, so I outsourced the deadline to a future version of me that does not exist yet.

The excuse is written by `main.py` (Python standard library only) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The program reads the file back and self-checks every gate rule: UTF-8, 1–200 characters, at most 30 words, exactly one sentence, pure ASCII, no leading/trailing whitespace, no trailing newline.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
