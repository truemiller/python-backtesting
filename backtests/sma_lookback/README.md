# SMA lookback

[`SmaLookback` strategy](../../strategies/sma_lookback.py). Buys above a 133-bar simple moving average (SMA) when both price lookback rules pass.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [ETH/USDT 15m](ethusdt-15m.py) | Default parameters | +3.47% | +54.99% | -2.11% | 904 | 42.26% |

## Run details

The original 2021 dataset is absent. This run uses the same checked-in ETH/USDT 15-minute files as the SMA crossover example.

- **ETH/USDT 15m** used 14,497 candles from 2023-01-01 00:00 to 2023-06-01 00:00 with 0.00% commission per side. [Data files](../../data/) match `ETHUSDT_15_2023-0[1-5]-*.csv`.

[Simulation assumptions and setup](../../README.md#method).
