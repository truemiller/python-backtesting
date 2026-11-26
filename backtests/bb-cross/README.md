# Bollinger Bands

[`BbCross` strategy](../../strategies/bb_cross.py). Trades outer-band touches and exits on a move through the middle band.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Sharpe | Profit factor | Win rate | Closed trades |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [ADA/USDT 1m](adausdt-1m.py) | Default parameters | ![-85.23%](../returns.svg#n8523) | +59.09% | -85.36% | -1.51e6 | 0.54 | 38.54% | 8,785 |

## Charts

![ADA/USDT 1m strategy equity, buy and hold, and drawdown](adausdt-1m.png)

## Run details

The original script varied `stopLoss`, which this strategy never uses. This run uses the default parameters.

- **ADA/USDT 1m** used 72,683 candles from 2023-01-01 00:00 to 2023-05-01 04:00 with 0.01% commission per side. [Data files](../../data/) match `ADAUSDT_1_2023-0[1-5]-*.csv`.

[Simulation assumptions and setup](../../README.md#method).
