# Bollinger Bands with EMA and fixed stops

[`BbEmaSl` strategy](../../strategies/bb_ema_stoploss.py). Filters band-touch entries with an exponential moving average (EMA) and sets a percentage stop.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [ADA/USDT 1m](adausdt-1m.py) | Total return | +15.66% | +59.93% | -8.34% | 630 | 68.89% |
| [BNB/USDT 1m](bnbusdt-1m.py) | Total return | +14.62% | +36.75% | -5.23% | 470 | 62.13% |
| [ETH/USDT 1m](ethusdt-1m.py) | Total return | +19.26% | +56.94% | -11.56% | 473 | 64.90% |

## Run details

- **ADA/USDT 1m** used 72,683 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.01% commission per side. [Data files](../../data/) match `ADAUSDT_1_2023-0[1-5]-*.csv`.
  - Selected `stopLoss=0.01`.
- **BNB/USDT 1m** used 62,603 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.01% commission per side. [Data files](../../data/) match `BNBUSDT_1_2023-0[1-5]-*.csv`.
  - Selected `stopLoss=0.1`.
- **ETH/USDT 1m** used 62,203 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.01% commission per side. [Data files](../../data/) match `ETHUSDT_1_2023-0[1-5]-*.csv`.
  - Selected `stopLoss=0.1`.

[Simulation assumptions and setup](../../README.md#method).
