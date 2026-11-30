# Crypto strategy backtests

Eleven [backtests](backtests/) cover seven [strategies](strategies/) using the checked-in [Bybit spot candles](data/).

## Results

Six of the 11 runs below were profitable. The ETH/USDT hourly run was the only one to beat buy and hold.

Return shading uses a single scale centred at zero. Gains and losses of the same size have the same colour intensity.

| Strategy source | Backtest script and results | Return | Buy & hold | Max drawdown | Sharpe | Profit factor | Win rate | Closed trades |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [`BbCross`](strategies/bb_cross.py) | [ADA/USDT 1m](backtests/bb-cross/adausdt-1m.py) ([results](backtests/bb-cross/)) | ![-85.23%](backtests/returns/n8523.svg) | +59.09% | -85.36% | -1.51e6 | 0.54 | 38.54% | 8,785 |
| [`BbCrossAtr`](strategies/bb_cross_atr.py) | [AVAX/USDT 1m](backtests/bb_cross_atr/avaxusdt-1m.py) ([results](backtests/bb_cross_atr/)) | ![-99.64%](backtests/returns/n9964.svg) | +56.87% | -99.68% | -1.03e12 | 0.53 | 41.19% | 5,237 |
| [`BbRsi`](strategies/bb_rsi.py) | [AVAX/USDT 1m](backtests/bb_rsi/avaxusdt-1m.py) ([results](backtests/bb_rsi/)) | ![-27.20%](backtests/returns/n2720.svg) | +56.87% | -33.46% | -8.99 | 0.69 | 53.73% | 268 |
| [`SmaLookback`](strategies/sma_lookback.py) | [ETH/USDT 15m](backtests/sma_lookback/ethusdt-15m.py) ([results](backtests/sma_lookback/)) | ![+3.47%](backtests/returns/p347.svg) | +54.99% | -2.11% | 1.70 | 1.10 | 42.26% | 904 |
| [`SmaCrossover`](strategies/sma_crossover.py) | [ETH/USDT 15m](backtests/sma-crossover/ethusdt-15m.py) ([results](backtests/sma-crossover/)) | ![-62.50%](backtests/returns/n6250.svg) | +55.69% | -65.39% | -22.34 | 0.44 | 25.00% | 100 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [ADA/USDT 1m](backtests/bb_ema_stoploss/adausdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | ![+15.66%](backtests/returns/p1566.svg) | +59.93% | -8.34% | 2.72 | 1.22 | 68.89% | 630 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [BNB/USDT 1m](backtests/bb_ema_stoploss/bnbusdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | ![+14.62%](backtests/returns/p1462.svg) | +36.75% | -5.23% | 2.04 | 1.39 | 62.13% | 470 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [ETH/USDT 1m](backtests/bb_ema_stoploss/ethusdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | ![+19.26%](backtests/returns/p1926.svg) | +56.94% | -11.56% | 0.57 | 1.43 | 64.90% | 473 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [ATOM/USDT 5m](backtests/bb_ema_atr_stoploss/atomusdt-5m.py) ([results](backtests/bb_ema_atr_stoploss/)) | ![+14.88%](backtests/returns/p1488.svg) | +18.98% | -10.42% | 0.95 | 1.24 | 45.69% | 232 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [AVAX/USDT 1m](backtests/bb_ema_atr_stoploss/avaxusdt-1m.py) ([results](backtests/bb_ema_atr_stoploss/)) | ![-8.61%](backtests/returns/n861.svg) | -0.26% | -8.64% | -37.03 | 0.30 | 37.50% | 168 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [ETH/USDT 1h](backtests/bb_ema_atr_stoploss/ethusdt-1h.py) ([results](backtests/bb_ema_atr_stoploss/)) | ![+28.61%](backtests/returns/p2861.svg) | -67.82% | -19.17% | 0.82 | 1.36 | 49.25% | 67 |

Each results link opens the strategy's charts and run details. The table shows the selected settings for scripts with a parameter grid, and the defaults for the others. The [ETH hourly report](backtests/bb_ema_atr_stoploss/) compares both settings.

## Requirements

- [Python 3.12-3.14](https://www.python.org/downloads/) and [Poetry 2.5.2](https://pypi.org/project/poetry/2.5.2/). The results were generated on Python 3.14.9.
- [Backtesting.py 0.6.6](https://pypi.org/project/Backtesting/0.6.6/) runs the simulations, [pandas 3.1.1](https://pypi.org/project/pandas/3.1.1/) reads and prepares the candles, and [ta 0.11.0](https://pypi.org/project/ta/0.11.0/) calculates indicators.

[pyproject.toml](pyproject.toml) pins the direct requirements and [poetry.lock](poetry.lock) records the full dependency set.

## Reproduce

```sh
poetry sync
poetry run python -m backtests.bb-cross.adausdt-1m
```

For another backtest, replace the folder and script name in the command, omitting `.py`. Add `--plot` to view the equity and trades.

## Method

Each run starts with 10,000 USDT and uses 1x margin. Commissions apply on entry and exit at the rate shown in each report. Shorts are simulated on spot data. Slippage and borrowing costs are omitted.

The loader keeps the first row of each headerless CSV, removes exact duplicates, and leaves gaps in the data. Buy and hold is the engine's close-to-close benchmark starting at the end of indicator warmup, before fees. Open positions affect final equity and are excluded from closed-trade statistics.

Sharpe uses annualized return and volatility. Near-zero annualized volatility can produce extreme Sharpe values. Profit factor divides summed winning trade returns by the magnitude of summed losing trade returns.

Charts show equity in USDT and drawdown from each strategy's running equity peak. Visible breaks mark gaps in the candle data.

Grid searches select settings on the same candles used to report performance. Results describe those historical windows.

## Acknowledgements

The [checked-in CSVs](data/) contain historical spot candles from [Bybit's MetaTrader 4 candle archive](https://public.bybit.com/kline_for_metatrader4/). Each report gives the actual coverage of the files used.

[Matplotlib](https://matplotlib.org/) generated the embedded results charts. The `--plot` option uses [Bokeh](https://docs.bokeh.org/) through Backtesting.py.
