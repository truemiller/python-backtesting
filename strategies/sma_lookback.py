from backtesting import Strategy

from ta.trend import SMAIndicator


"""
This strategy uses a 133-period Simple Moving Average (SMA) to detect buying opportunities based on recent price momentum.

- The strategy checks if the current closing price is above the 133-period SMA.
- It then looks back at the closing prices from 18 and 36 periods ago:
  - Buy signal 1: The price increase over the past 18 periods must exceed the "extreme" threshold (-0.005 by default, meaning no significant price drop).
  - Buy signal 2: The current price must be greater than the price 36 periods ago.

- If both signals are satisfied and there is no open position, a buy order is placed.
- Each buy sets a take-profit (TP) target of 0.75% and a stop-loss (SL) at 0.5%.

The strategy is backtested using ETH/USDT 15-minute data, with no leverage and no commission.
"""

# Define the custom strategy
class SmaLookback(Strategy):
    sma = 133  # 133-period SMA for trend detection
    backLong = 18  # Lookback period for price comparison (18 periods)
    backShort = 18  # Shorter lookback period for signal calculation
    extreme = -0.005  # Threshold for price increase check

    def init(self):
        indicator = SMAIndicator(close=self.data.Close.s, window=self.sma)
        self.trend = self.I(indicator.sma_indicator)

    def next(self):
        closes = self.data.Close
        if self.position or len(closes) <= self.backLong * 2:
            return

        close = closes[-1]
        recent_close = closes[-1 - self.backLong]
        earlier_close = closes[-1 - 2 * self.backLong]
        if (
            close > self.trend[-1]
            and close / recent_close - 1 > self.extreme
            and close > earlier_close
        ):
            self.buy(size=1, tp=close * 1.0075, sl=close * 0.995)

