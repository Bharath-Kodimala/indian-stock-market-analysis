import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class DemoMarketDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "data" / "demo-market.json").open(encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def test_fixture_is_explicitly_synthetic(self):
        self.assertIs(self.data["synthetic"], True)
        self.assertEqual(self.data["data_status"], "SYNTHETIC_NOT_MARKET_DATA")
        self.assertIn("fabricated", self.data["disclaimer"].lower())

    def test_instruments_have_unique_symbols_and_valid_values(self):
        instruments = self.data["instruments"]
        symbols = [item["symbol"] for item in instruments]
        self.assertTrue(instruments)
        self.assertEqual(len(symbols), len(set(symbols)))
        for item in instruments:
            with self.subTest(symbol=item["symbol"]):
                self.assertGreater(item["price"], 0)
                self.assertGreater(item["previous_close"], 0)
                self.assertGreaterEqual(item["rsi14"], 0)
                self.assertLessEqual(item["rsi14"], 100)
                self.assertGreaterEqual(item["volume"], 0)
                self.assertGreaterEqual(len(item["sparkline"]), 2)
                self.assertTrue(all(value > 0 for value in item["sparkline"]))

    def test_fixture_does_not_use_real_ticker_symbols(self):
        for item in self.data["instruments"]:
            self.assertTrue(item["symbol"].startswith("DEMO-"))


class PublicRealSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "data" / "real-market.json").open(encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def test_real_snapshot_is_not_marked_synthetic(self):
        self.assertIs(self.data["synthetic"], False)
        self.assertIn(self.data["mode"], {"PUBLIC_NSE_SNAPSHOT", "PUBLIC_REAL_MARKET_SNAPSHOT"})
        self.assertEqual(self.data["timezone"], "Asia/Kolkata")
        self.assertIn("source", self.data)
        self.assertIn("source_url", self.data)
        self.assertIn("warning", self.data)

    def test_real_status_and_errors_are_structured(self):
        self.assertIn(self.data["data_status"], {"AVAILABLE", "UNAVAILABLE"})
        self.assertIsInstance(self.data["instruments"], list)
        self.assertIsInstance(self.data["errors"], list)

    def test_available_real_rows_are_valid(self):
        symbols = [item["symbol"] for item in self.data["instruments"]]
        self.assertEqual(len(symbols), len(set(symbols)))
        for item in self.data["instruments"]:
            with self.subTest(symbol=item["symbol"]):
                self.assertTrue(item["symbol"])
                self.assertGreater(item["last_price"], 0)
                self.assertIn("source", item)
                self.assertIn("source_url", item)

    def test_yahoo_fallback_is_explicitly_labeled(self):
        if self.data["source"].startswith("Public Yahoo"):
            for item in self.data["instruments"]:
                self.assertIn("delayed/unverified", item["source"])


if __name__ == "__main__":
    unittest.main()
