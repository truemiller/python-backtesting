from backtests._shared import load_candles, run_backtest
from strategies.bb_ema_atr_stoploss import BbEmaAtrSl


if __name__ == "__main__":
    run_backtest(
        load_candles("ATOMUSDT_5_2023-0[1-5]-*.csv"),
        BbEmaAtrSl,
        commission=0.0006,
        maximize="Avg. Trade [%]",
        atrLength=range(5, 25, 5),
        atrMult=range(1, 4),
        bbLength=range(5, 30, 5),
        emaLength=range(20, 100, 20),
        constraint=lambda params: params.emaLength > params.bbLength,
    )
