# The Printer Excuse Open

[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/khaliefk/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/khaliefk/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

One excuse line for the printer that dies with a deadline on the line. The line sets a golf scorecard, printed in color without a fuss, against a contract due at nine. That contrast carries the joke: the machine handles trivia and collapses when the page matters. The last two words do the work, so the line reads in one breath and sounds like something said out loud beside the machine.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the line against the bounty gate (UTF-8, 1-160 characters, one line) and against the stock printer phrases the brief rules out, then writes it out. If `/output` is not writable, it falls back to `entry.txt` in the current folder.
