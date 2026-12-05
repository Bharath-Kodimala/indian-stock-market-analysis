import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class PaperOnlyGuardrailTests(unittest.TestCase):
    def test_frontend_has_no_broker_order_endpoint(self):
        source = (ROOT / "assets" / "app.js").read_text(encoding="utf-8").lower()
        self.assertNotIn("place_order", source)
        self.assertNotIn("api_key", source)
        self.assertNotIn("access_token", source)
        self.assertIn("localstorage", source)
        self.assertIn("no broker order was sent", source)

    def test_trade_fee_and_validation_exist(self):
        source = (ROOT / "assets" / "app.js").read_text(encoding="utf-8")
        self.assertRegex(source, re.compile(r"FEE_RATE\s*=\s*0\.001"))
        self.assertIn("Number.isInteger(quantity)", source)
        self.assertIn("Insufficient demo cash", source)
        self.assertIn("Not enough simulated shares", source)


if __name__ == "__main__":
    unittest.main()
