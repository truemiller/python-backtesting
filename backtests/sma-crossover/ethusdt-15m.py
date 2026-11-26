from backtests._shared import load_candles, run_backtest
from strategies.sma_crossover import SmaCrossover


if __name__ == "__main__":
    run_backtest(
        load_candles("ETHUSDT_15_2023-0[1-5]-*.csv"),
        SmaCrossover,
        commission=0.008,
        maximize="Win Rate [%]",
        fastSmaWindow=range(10, 100, 10),
        slowSmaWindow=range(10, 200, 10),
        constraint=lambda params: params.fastSmaWindow < params.slowSmaWindow,
    )
