# Moving-average timing study

Can a simple rule, hold the ETF only when it is above its moving average, beat buying and holding it?

**No reliable edge. The rule mainly lowers the size of drawdowns.**

## Who did what

- **Mine:** this was my learning project. I worked through the lessons, asked for tests on several funds and ran them.
- **AI:** Claude tutored and reviewed, and wrote or edited the main backtest scripts (lessons 10 to 13) when I asked it to. The charts and the extended statistics on this page were produced by Claude, an AI assistant.

## Data used

Daily prices for SPY, QQQ, IWM and DIA from Yahoo Finance, 2015 to 2026-11-27, saved as Parquet.

![The four price series](img/ma_data.png)

*The four price series*

First rows of the SPY file:

| Date | SPY close |
| --- | --- |
| 2015-01-02 | 169.27 |
| 2015-01-05 | 166.21 |
| 2015-01-06 | 164.65 |
| 2015-01-07 | 166.70 |
| 2015-01-08 | 169.65 |

## Method

- Signal uses yesterday's close, so no future data.
- 0.2% cost on every switch.
- Average length (10 to 200 days) chosen on 2015 to 2021 only.
- That choice tested on 2022 onwards, 1231 trading days.

## Out-of-sample results, 2022 onwards

|  | Total return | Yearly growth | Volatility | Sharpe | Worst drawdown |
| --- | --- | --- | --- | --- | --- |
| SPY buy and hold | +63.4% | +10.6% | 17.6% | 0.66 | -24.5% |
| SPY 200-day rule | +30.7% | +5.6% | 11.6% | 0.53 | -23.3% |
| QQQ buy and hold | +68.4% | +11.3% | 23.8% | 0.57 | -34.8% |
| QQQ 150-day rule | +69.3% | +11.4% | 15.4% | 0.78 | -15.2% |
| IWM buy and hold | +30.5% | +5.6% | 22.5% | 0.35 | -27.5% |
| IWM 200-day rule | +10.1% | +2.0% | 15.4% | 0.20 | -19.3% |
| DIA buy and hold | +51.9% | +8.9% | 15.1% | 0.64 | -20.8% |
| DIA 200-day rule | +7.3% | +1.5% | 11.3% | 0.18 | -22.2% |

![Growth of $1 in the test period](img/ma_equity.png)

*Growth of $1 in the test period*

![Fall from the previous peak](img/ma_drawdown.png)

*Fall from the previous peak*

## Is any difference real?

Block bootstrap: 5,000 resamples of 20-day blocks, keeping rule and buy-and-hold on the same days.

| Fund | Sharpe, rule minus holding | 95% interval | Resamples where rule wins |
| --- | --- | --- | --- |
| SPY | -0.13 | -0.68 to +0.61 | 40% |
| QQQ | +0.21 | -0.42 to +0.81 | 72% |
| IWM | -0.15 | -0.77 to +0.48 | 33% |
| DIA | -0.46 | -1.07 to +0.19 | 9% |

Every interval includes zero, so none of the four differences can be told apart from chance, including the QQQ win.

## A second idea that failed

A SPY and QQQ pairs trade on 2015 to 2021 made 10.2% before costs (Sharpe 0.42) and lost about 36% after costs (Sharpe -1.9). The price ratio trends, so it does not reliably return to its average.

## Limits

- Four funds that are all large US equity indices.
- Sharpe ratios ignore the risk-free rate.
- Time out of the market earns nothing here; cash interest would help the rule slightly.

---

Python, pandas and yfinance. Not investment advice.
