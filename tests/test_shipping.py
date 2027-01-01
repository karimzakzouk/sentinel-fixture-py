import unittest

from shipping.rates import calculate_shipping


class TestCalculateShipping(unittest.TestCase):
    def test_domestic_shipping(self):
        self.assertEqual(calculate_shipping(2.0, "DOMESTIC"), 10.0)

    def test_express_shipping(self):
        self.assertEqual(calculate_shipping(3.0, "EXPRESS"), 36.0)

    def test_zero_weight(self):
        self.assertEqual(calculate_shipping(0.0, "DOMESTIC"), 0.0)


if __name__ == "__main__":
    unittest.main()
