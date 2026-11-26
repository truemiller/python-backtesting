# SMA crossover

[`SmaCrossover` strategy](../../strategies/sma_crossover.py). Trades crosses between fast and slow simple moving averages.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [ETH/USDT 15m](ethusdt-15m.py) | Win rate | -62.50% | +55.69% | -65.39% | 100 | 25.00% |

## Run details

The search requires the fast window to be shorter than the slow window. It selects for win rate, and the commission is 0.80% per side.

- **ETH/USDT 15m** used 14,497 candles from 2023-01-01 00:00 to 2023-06-01 00:00 with 0.80% commission per side. [Data files](../../data/) match `ETHUSDT_15_2023-0[1-5]-*.csv`.
  - Selected `fastSmaWindow=50,slowSmaWindow=80`.

[Simulation assumptions and setup](../../README.md#method).
