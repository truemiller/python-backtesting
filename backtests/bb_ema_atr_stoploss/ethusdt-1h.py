from backtests._shared import load_candles, run_backtest
from strategies.bb_ema_atr_stoploss import BbEmaAtrSl


if __name__ == "__main__":
    run_backtest(
        load_candles("ETHUSDT_60_2022-*.csv"),
        BbEmaAtrSl,
        commission=0.0003,
        maximize="Sharpe Ratio",
        compare_default=True,
        bbLength=20,
        bbMult=2,
        emaLength=range(10, 100, 10),
        atrLength=14,
        atrMult=range(1, 5),
        atrMultMult=range(1, 5),
        constraint=lambda params: params.emaLength > params.bbLength,
    )
