import unittest
from shipping.rates import calculate_shipping

class TestCalculateShippingKeyError(unittest.TestCase):
    def test_unknown_zone_keyerror(self):
        # The test triggers unhandled KeyError when an unknown zone is used
        # specifically 'INTL_PRIORITY' which does not exist in ZONE_RATES
        # This should cause a KeyError in the base version
        cost = calculate_shipping(1.0, "INTL_PRIORITY")
        # We do not catch exception here because we want the base test to fail with KeyError

if __name__ == "__main__":
    unittest.main()
