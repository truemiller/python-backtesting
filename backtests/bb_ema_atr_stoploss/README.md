# Bollinger Bands with EMA and ATR exits

[`BbEmaAtrSl` strategy](../../strategies/bb_ema_atr_stoploss.py). Filters band-touch entries with an EMA and sets stops and targets using ATR.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Sharpe | Profit factor | Win rate | Closed trades |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [ATOM/USDT 5m](atomusdt-5m.py) | Average trade | ![+14.88%](../returns.svg#p1488) | +18.98% | -10.42% | 0.95 | 1.24 | 45.69% | 232 |
| [AVAX/USDT 1m](avaxusdt-1m.py) | Total return | ![-8.61%](../returns.svg#n861) | -0.26% | -8.64% | -37.03 | 0.30 | 37.50% | 168 |
| [ETH/USDT 1h](ethusdt-1h.py) | Default parameters | ![-3.95%](../returns.svg#n395) | -68.00% | -10.29% | -0.47 | 0.92 | 30.77% | 130 |
| [ETH/USDT 1h](ethusdt-1h.py) | Sharpe Ratio | ![+28.61%](../returns.svg#p2861) | -67.82% | -19.17% | 0.82 | 1.36 | 49.25% | 67 |

## Charts

![ATOM/USDT 5m strategy equity, buy and hold, and drawdown](atomusdt-5m.png)

![AVAX/USDT 1m strategy equity, buy and hold, and drawdown](avaxusdt-1m.png)

![ETH/USDT 1h equity and drawdown for default and selected settings, with buy and hold](ethusdt-1h.png)

## Run details

AVAX uses the March file selected by the original script. The ETH hourly example runs both the default settings and the Sharpe-ratio grid.

- **ATOM/USDT 5m** used 23,323 candles from 2023-01-01 00:00 to 2023-05-08 04:00 with 0.06% commission per side. [Data files](../../data/) match `ATOMUSDT_5_2023-0[1-5]-*.csv`.
  - Selected `atrLength=20,atrMult=3,bbLength=20,emaLength=60`.
- **AVAX/USDT 1m** used 37,681 candles from 2023-03-01 00:00 to 2023-03-27 04:00 with 0.06% commission per side. [Data files](../../data/) match `AVAXUSDT_1_2023-03-*.csv`.
  - Selected `atrLength=20,atrMult=1,bbLength=20,emaLength=30`.
- **ETH/USDT 1h** used 8,761 candles from 2022-01-01 00:00 to 2023-01-01 00:00 with 0.03% commission per side. [Data files](../../data/) match `ETHUSDT_60_2022-*.csv`.
  - Selected `bbLength=20,bbMult=2,emaLength=80,atrLength=14,atrMult=4,atrMultMult=1`.

[Simulation assumptions and setup](../../README.md#method).
