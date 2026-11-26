# Bollinger Bands with EMA and ATR exits

[`BbEmaAtrSl` strategy](../../strategies/bb_ema_atr_stoploss.py). Filters band-touch entries with an EMA and sets stops and targets using ATR.

| Backtest | Selection | Return | Buy & hold | Max drawdown | Closed trades | Win rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [ATOM/USDT 5m](atomusdt-5m.py) | Average trade | +14.88% | +18.98% | -10.42% | 232 | 45.69% |
| [AVAX/USDT 1m](avaxusdt-1m.py) | Total return | -8.61% | -0.26% | -8.64% | 168 | 37.50% |
| [ETH/USDT 1h](ethusdt-1h.py) | Default parameters | -3.95% | -68.00% | -10.29% | 130 | 30.77% |
| [ETH/USDT 1h](ethusdt-1h.py) | Sharpe Ratio | +28.61% | -67.82% | -19.17% | 67 | 49.25% |

## Run details

AVAX uses the March file selected by the original script. The ETH hourly example runs both the default settings and the Sharpe-ratio grid.

- **ATOM/USDT 5m** used 23,323 candles from 2023-01-01 00:00 to 2023-05-08 04:00 with 0.06% commission per side. [Data files](../../data/) match `ATOMUSDT_5_2023-0[1-5]-*.csv`.
  - Selected `atrLength=20,atrMult=3,bbLength=20,emaLength=60`.
- **AVAX/USDT 1m** used 37,681 candles from 2023-03-01 00:00 to 2023-03-27 04:00 with 0.06% commission per side. [Data files](../../data/) match `AVAXUSDT_1_2023-03-*.csv`.
  - Selected `atrLength=20,atrMult=1,bbLength=20,emaLength=30`.
- **ETH/USDT 1h** used 8,761 candles from 2022-01-01 00:00 to 2023-01-01 00:00 with 0.03% commission per side. [Data files](../../data/) match `ETHUSDT_60_2022-*.csv`.
  - Selected `bbLength=20,bbMult=2,emaLength=80,atrLength=14,atrMult=4,atrMultMult=1`.

[Simulation assumptions and setup](../../README.md#method).
