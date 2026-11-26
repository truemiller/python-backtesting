from backtests._shared import load_candles, run_backtest
from strategies.bb_cross_atr import BbCrossAtr


if __name__ == "__main__":
    run_backtest(
        load_candles("AVAXUSDT_1_2023-0[1-5]-*.csv"),
        BbCrossAtr,
        commission=0.0006,
    )
