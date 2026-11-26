# Crypto strategy backtests

Eleven [backtests](backtests/) cover seven [strategies](strategies/) using the checked-in [Bybit spot candles](data/).

## Results

Six of the 11 runs below were profitable. The ETH/USDT hourly run was the only one to beat buy and hold.

| Strategy source | Backtest script and results | Return | Buy & hold | Max drawdown | Closed trades |
| --- | --- | ---: | ---: | ---: | ---: |
| [`BbCross`](strategies/bb_cross.py) | [ADA/USDT 1m](backtests/bb-cross/adausdt-1m.py) ([results](backtests/bb-cross/)) | -85.23% | +59.09% | -85.36% | 8,785 |
| [`BbCrossAtr`](strategies/bb_cross_atr.py) | [AVAX/USDT 1m](backtests/bb_cross_atr/avaxusdt-1m.py) ([results](backtests/bb_cross_atr/)) | -99.64% | +56.87% | -99.68% | 5,237 |
| [`BbRsi`](strategies/bb_rsi.py) | [AVAX/USDT 1m](backtests/bb_rsi/avaxusdt-1m.py) ([results](backtests/bb_rsi/)) | -27.20% | +56.87% | -33.46% | 268 |
| [`SmaLookback`](strategies/sma_lookback.py) | [ETH/USDT 15m](backtests/sma_lookback/ethusdt-15m.py) ([results](backtests/sma_lookback/)) | +3.47% | +54.99% | -2.11% | 904 |
| [`SmaCrossover`](strategies/sma_crossover.py) | [ETH/USDT 15m](backtests/sma-crossover/ethusdt-15m.py) ([results](backtests/sma-crossover/)) | -62.50% | +55.69% | -65.39% | 100 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [ADA/USDT 1m](backtests/bb_ema_stoploss/adausdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | +15.66% | +59.93% | -8.34% | 630 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [BNB/USDT 1m](backtests/bb_ema_stoploss/bnbusdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | +14.62% | +36.75% | -5.23% | 470 |
| [`BbEmaSl`](strategies/bb_ema_stoploss.py) | [ETH/USDT 1m](backtests/bb_ema_stoploss/ethusdt-1m.py) ([results](backtests/bb_ema_stoploss/)) | +19.26% | +56.94% | -11.56% | 473 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [ATOM/USDT 5m](backtests/bb_ema_atr_stoploss/atomusdt-5m.py) ([results](backtests/bb_ema_atr_stoploss/)) | +14.88% | +18.98% | -10.42% | 232 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [AVAX/USDT 1m](backtests/bb_ema_atr_stoploss/avaxusdt-1m.py) ([results](backtests/bb_ema_atr_stoploss/)) | -8.61% | -0.26% | -8.64% | 168 |
| [`BbEmaAtrSl`](strategies/bb_ema_atr_stoploss.py) | [ETH/USDT 1h](backtests/bb_ema_atr_stoploss/ethusdt-1h.py) ([results](backtests/bb_ema_atr_stoploss/)) | +28.61% | -67.82% | -19.17% | 67 |

The table shows the selected settings for scripts with a parameter grid, and the defaults for the others. The [ETH hourly report](backtests/bb_ema_atr_stoploss/) also includes its default run.

## Reproduce

Use Python 3.12-3.14 and Poetry 2.5.2. The results were generated on Python 3.14.9.

```sh
poetry sync
poetry run python -m backtests.bb-cross.adausdt-1m
```

For another backtest, replace the folder and script name in the command, omitting `.py`. Add `--plot` to view the equity and trades.

## Method

Each run starts with 10,000 USDT and uses 1x margin. Commissions apply on entry and exit at the rate shown in each report. Shorts are simulated on spot data. Slippage and borrowing costs are omitted.

The loader keeps the first row of each headerless CSV, removes exact duplicates, and leaves gaps in the data. Buy and hold is the engine's close-to-close benchmark starting at the end of indicator warmup, before fees. Open positions affect final equity and are excluded from closed-trade statistics.

Grid searches select settings on the same candles used to report performance. Results describe those historical windows.
