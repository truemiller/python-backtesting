from backtests._shared import load_candles, run_backtest
from strategies.bb_ema_stoploss import BbEmaSl


if __name__ == "__main__":
    run_backtest(
        load_candles("BNBUSDT_1_2023-0[1-5]-*.csv"),
        BbEmaSl,
        commission=0.0001,
        maximize="Return [%]",
        stopLoss=[0.0025, 0.005, 0.1, 0.15, 0.2],
    )
