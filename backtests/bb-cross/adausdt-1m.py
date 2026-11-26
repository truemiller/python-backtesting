from backtests._shared import load_candles, run_backtest
from strategies.bb_cross import BbCross


if __name__ == "__main__":
    run_backtest(
        load_candles("ADAUSDT_1_2023-0[1-5]-*.csv"),
        BbCross,
        commission=0.0001,
    )
