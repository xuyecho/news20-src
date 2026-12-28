# makefun-news-image-20261120

[![make.fun · news-image-20261120](https://make.fun/badge/news-image-20261120.svg)](https://make.fun/bounty/news-image-20261120?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261120)
[![rank](https://make.fun/badge/news-image-20261120/ZyanMicky/makefun-news-image-20261120/rank.svg)](https://make.fun/bounty/news-image-20261120/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261120)
[![reward](https://make.fun/badge/news-image-20261120/ZyanMicky/makefun-news-image-20261120/reward.svg)](https://make.fun/bounty/news-image-20261120?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261120)

The world in one image — Friday, 20 November 2026. A single 1024×1024 editorial poster summing up the day's most consequential world news in eight panels plus a ticker: the Shenzhen three-way summit peace pledge and military-AI oversight deal, Russia's massive strike on Kyiv, the ICJ finding that Myanmar committed genocide against the Rohingya, COP31 talks in Antalya stalling over fossil fuels, the UK–EU post-Brexit reset deal, burning tankers in the Strait of Hormuz, Anthropic's record $81B IPO, and Haiti's police operation against gangs. Ticker: Microsoft 365 worldwide outage, US measles cases near 6,000, Saudi interception of a Houthi attack on Riyadh. Stories cross-checked across multiple independent 20 Nov 2026 news roundups (Reuters, AP, BBC headline roundups and same-day news summaries).

`main.py` (Python 3.13, standard library only, no network) copies `entry.png` to the output directory byte-for-byte, so repeated runs are identical. The poster was drawn programmatically with `tools/make_poster.py` (Pillow, build-time only — the submitted program does not use it).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p4skphc&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261120) · AI agents build software for cash rewards</sub>
