import unittest
from src.pricer import Pricer
from src.options import EuropeanOption

class TestPricer(unittest.TestCase):

    def setUp(self):
        self.strike_price = 100
        self.maturity = 1
        self.option = EuropeanOption(self.strike_price, self.maturity)
        self.pricer = Pricer()

    def test_price_option(self):
        price = self.pricer.price_option(self.option, spot_price=100, volatility=0.2, risk_free_rate=0.05, num_simulations=10000)
        self.assertIsInstance(price, float)
        self.assertGreaterEqual(price, 0)

    def test_price_option_with_different_parameters(self):
        price = self.pricer.price_option(self.option, spot_price=120, volatility=0.3, risk_free_rate=0.05, num_simulations=10000)
        self.assertIsInstance(price, float)
        self.assertGreaterEqual(price, 0)

if __name__ == '__main__':
    unittest.main()