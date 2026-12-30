# Python finance lessons

How I'm learning Python for finance, from my first line in November 2026 to a tested trading rule and option pricing.

![Rule against buy and hold](img/ma_equity.png)

**Main result:** the [moving-average study](MOVING_AVERAGE_STUDY.md). I tested whether owning an ETF only above its moving average beats simply holding it. On four funds, I found no reliable edge.

## The lessons

| Lesson | Topic |
| --- | --- |
| 01 | Return of one trade |
| 02 | Lists of prices |
| 03 | Loops and daily returns |
| 04, 04b | Functions |
| 05 | Up days, down days and the best day |
| 06, 06a | Loading SPY prices with yfinance |
| 07 | Moving averages and a first chart |
| 08 | Turning a moving average into a signal |
| 09 | First backtest, without look-ahead |
| 10 | Trading costs on several funds |
| 11 | Choosing a rule on training data only |
| 12 | Testing that rule on unseen years |
| 13 | The whole study in one script |
| 14 | Saving data as Parquet |
| 15 | Luck: 1,000 people flip 100 coins |
| 16 | Bootstrap: is a result more than luck? |
| 17 | SPY and QQQ pairs trade |
| 18 | Volatility year by year |
| 19 | Pricing a call by simulation |
| 20 | Black-Scholes prices on a grid |
| 21 | Finding implied volatility |

## How I work

Claude is my tutor: it explains, gives hints and reviews my code. It wrote or edited lessons 10 to 13 when I asked it to. The full split is in the study.

## Run it

```bash
pip install -r requirements.txt
python lessons/lesson14.py   # downloads and saves prices first
python lessons/lesson13.py   # the full study
```

Not investment advice.
