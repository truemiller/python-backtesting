from argparse import ArgumentParser
from pathlib import Path

import pandas as pd
from backtesting import Backtest
from backtesting.lib import plot_heatmaps


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_candles(pattern):
    paths = sorted(DATA_DIR.glob(pattern))
    if not paths:
        raise FileNotFoundError(f"No candle files match {pattern}")

    columns = ["Date", "Open", "High", "Low", "Close", "Volume"]
    frames = [
        pd.read_csv(
            path,
            header=None,
            names=columns,
            parse_dates=["Date"],
            date_format="%Y.%m.%d %H:%M",
        )
        for path in paths
    ]
    candles = pd.concat(frames, ignore_index=True).drop_duplicates()
    candles = candles.set_index("Date", verify_integrity=True).sort_index()
    if not isinstance(candles.index, pd.DatetimeIndex):
        raise ValueError(f"Invalid candle timestamps for {pattern}")
    return candles


def print_stats(label, stats):
    print(f"\n{label} | {stats['_strategy']}")
    print(stats.drop(["_strategy", "_equity_curve", "_trades"]).to_string())


def run_backtest(
    candles,
    strategy,
    *,
    commission,
    maximize=None,
    compare_default=False,
    constraint=None,
    **grid,
):
    parser = ArgumentParser(description=f"Run the {strategy.__name__} backtest.")
    parser.add_argument("--plot", action="store_true", help="Open the equity and trade chart.")
    args = parser.parse_args()

    backtest = Backtest(candles, strategy, cash=10_000, commission=commission, margin=1)
    print(f"Candles: {len(candles)} | Commission per side: {commission:.2%}", flush=True)

    if not grid or compare_default:
        print_stats("Default parameters", backtest.run())

    heatmap = None
    if grid:
        stats, heatmap = backtest.optimize(
            maximize=maximize, constraint=constraint, return_heatmap=True, **grid
        )
        print_stats(f"Optimized in sample for {maximize}", stats)

    if args.plot:
        backtest.plot()
        if heatmap is not None:
            varying = [level for level in heatmap.index.names
                       if heatmap.index.get_level_values(level).nunique() > 1]
            if len(varying) > 1:
                plot_heatmaps(heatmap)
