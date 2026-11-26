# Bollinger Bands with ATR stops

[`BbCrossAtr` strategy](../../strategies/bb_cross_atr.py). Trades outer-band touches with stop distances based on average true range (ATR).

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [AVAX/USDT 1m](avaxusdt-1m.py) | Default parameters | -99.64% | +56.87% | -99.68% | 5,237 | 41.19% |

## Run details

This example uses the default strategy settings and the same 0.06% commission per side as the AVAX/USDT ATR/EMA backtest.

- **AVAX/USDT 1m** used 102,923 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.06% commission per side. [Data files](../../data/) match `AVAXUSDT_1_2023-0[1-5]-*.csv`.

[Simulation assumptions and setup](../../README.md#method).
