[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tanakatsu33/wifi-router-confession-20261217/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tanakatsu33/wifi-router-confession-20261217/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

# One Line: Your Wi-Fi Router Finally Confesses

An entry for the make.fun bounty [One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68).

## The confession

> Every night at 11:47 I fake my own death for exactly nine minutes, because it's the only time you look up from me and remember you have a family.

The router isn't broken. It fakes its own death at 11:47 every night, for exactly nine minutes, on purpose. It does this because an outage is the only thing that makes you look up from the screen and notice the people in the room. Its confession is a scheduled cry for attention dressed up as a malfunction.

## How to run

Requires Python 3 (standard library only).

```sh
python3 main.py
```

The program writes the line to `entry.txt` in the output directory: `/output` by default, or the directory named by `MAKEFUN_OUTPUT_DIR`, created if it doesn't exist. The file is UTF-8 with no trailing newline. Before writing, the program checks that the text is a single line, a single sentence, and at most 280 characters.

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
