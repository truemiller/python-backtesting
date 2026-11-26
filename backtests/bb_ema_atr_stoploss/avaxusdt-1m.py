from backtests._shared import load_candles, run_backtest
from strategies.bb_ema_atr_stoploss import BbEmaAtrSl


if __name__ == "__main__":
    run_backtest(
        load_candles("AVAXUSDT_1_2023-03-*.csv"),
        BbEmaAtrSl,
        commission=0.0006,
        maximize="Return [%]",
        atrLength=range(5, 25, 5),
        atrMult=range(1, 4),
        bbLength=range(5, 25, 5),
        emaLength=range(10, 100, 10),
        constraint=lambda params: params.emaLength > params.bbLength,
    )
