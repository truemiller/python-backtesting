# Bollinger Bands

[`BbCross` strategy](../../strategies/bb_cross.py). Trades outer-band touches and exits on a move through the middle band.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [ADA/USDT 1m](adausdt-1m.py) | Default parameters | -85.23% | +59.09% | -85.36% | 8,785 | 38.54% |

## Run details

The original script varied `stopLoss`, which this strategy never uses. This run uses the default parameters.

- **ADA/USDT 1m** used 72,683 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.01% commission per side. [Data files](../../data/) match `ADAUSDT_1_2023-0[1-5]-*.csv`.

[Simulation assumptions and setup](../../README.md#method).
