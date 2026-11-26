# Strategies

| Strategy | Trading rule | Backtests and charts |
| --- | --- | --- |
| [`BbCross`](bb_cross.py) | Trades outer-band touches and exits on a move through the middle band. | [Results](../backtests/bb-cross/) |
| [`BbCrossAtr`](bb_cross_atr.py) | Trades outer-band touches with stop distances based on average true range (ATR). | [Results](../backtests/bb_cross_atr/) |
| [`BbRsi`](bb_rsi.py) | Filters band-touch entries with the Relative Strength Index (RSI). | [Results](../backtests/bb_rsi/) |
| [`SmaLookback`](sma_lookback.py) | Buys above a 133-bar simple moving average (SMA) when both price lookback rules pass. | [Results](../backtests/sma_lookback/) |
| [`SmaCrossover`](sma_crossover.py) | Trades crosses between fast and slow simple moving averages. | [Results](../backtests/sma-crossover/) |
| [`BbEmaSl`](bb_ema_stoploss.py) | Filters band-touch entries with an exponential moving average (EMA) and sets a percentage stop. | [Results](../backtests/bb_ema_stoploss/) |
| [`BbEmaAtrSl`](bb_ema_atr_stoploss.py) | Filters band-touch entries with an EMA and sets stops and targets using ATR. | [Results](../backtests/bb_ema_atr_stoploss/) |
