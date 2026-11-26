from backtests._shared import load_candles, run_backtest
from strategies.bb_ema_stoploss import BbEmaSl


if __name__ == "__main__":
    run_backtest(
        load_candles("ADAUSDT_1_2023-0[1-5]-*.csv"),
        BbEmaSl,
        commission=0.0001,
        maximize="Return [%]",
        stopLoss=[0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05],
    )
