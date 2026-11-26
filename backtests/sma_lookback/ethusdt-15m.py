from backtests._shared import load_candles, run_backtest
from strategies.sma_lookback import SmaLookback


if __name__ == "__main__":
    run_backtest(
        load_candles("ETHUSDT_15_2023-0[1-5]-*.csv"),
        SmaLookback,
        commission=0,
    )
