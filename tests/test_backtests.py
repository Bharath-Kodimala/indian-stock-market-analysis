import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("historical_backtests", ROOT / "scripts" / "run_historical_backtests.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class StrategyBacktestTests(unittest.TestCase):
    def test_five_strategies_are_registered(self):
        expected = {"buy_hold", "sma_20_50", "rsi_14", "breakout_55", "momentum_20_5"}
        closes = [100.0 + index * 0.5 for index in range(100)]
        for strategy in expected:
            positions = MODULE.strategy_positions(strategy, closes)
            self.assertEqual(len(positions), len(closes))
            self.assertTrue(all(position in (0.0, 1.0) for position in positions))

    def test_buy_hold_always_invested(self):
        closes = [100.0, 101.0, 99.0, 102.0]
        positions = MODULE.strategy_positions("buy_hold", closes)
        self.assertEqual(positions, [1.0, 1.0, 1.0, 1.0])

    def test_rsi_returns_valid_range(self):
        rising = [100.0 + index for index in range(30)]
        falling = [130.0 - index for index in range(30)]
        self.assertEqual(MODULE.rsi(rising, 14), 100.0)
        self.assertGreaterEqual(MODULE.rsi(falling, 14), 0.0)
        self.assertLessEqual(MODULE.rsi(falling, 14), 100.0)

    def test_max_drawdown_is_not_negative(self):
        curve = [100.0, 95.0, 110.0, 80.0, 120.0]
        drawdown = MODULE.max_drawdown(curve)
        self.assertGreaterEqual(drawdown, 0.0)
        self.assertLessEqual(drawdown, 1.0)

    def test_backtest_result_schema_is_safe(self):
        series = []
        for index in range(80):
            series.append({"date": f"2026-{index:03d}", "A": 100.0 + index * 0.2, "B": 200.0 - index * 0.1})
        result = MODULE.run_strategy("buy_hold", series, ["A", "B"])
        self.assertIn("strategy", result)
        self.assertIn("terminal_value", result)
        self.assertIn("max_drawdown_pct", result)
        self.assertGreater(result["terminal_value"], 0.0)


if __name__ == "__main__":
    unittest.main()
