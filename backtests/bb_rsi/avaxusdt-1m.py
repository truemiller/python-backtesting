from backtests._shared import load_candles, run_backtest
from strategies.bb_rsi import BbRsi


if __name__ == "__main__":
    run_backtest(
        load_candles("AVAXUSDT_1_2023-0[1-5]-*.csv"),
        BbRsi,
        commission=0.0006,
    )
