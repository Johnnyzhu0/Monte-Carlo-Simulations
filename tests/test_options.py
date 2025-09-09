import unittest
from src.options import EuropeanOption

class TestEuropeanOption(unittest.TestCase):

    def setUp(self):
        self.strike_price = 100
        self.maturity = 1
        self.option = EuropeanOption(self.strike_price, self.maturity)

    def test_payoff_call_option(self):
        stock_price_at_maturity = 120
        expected_payoff = max(0, stock_price_at_maturity - self.strike_price)
        self.assertEqual(self.option.payoff(stock_price_at_maturity), expected_payoff)

    def test_payoff_put_option(self):
        stock_price_at_maturity = 80
        expected_payoff = max(0, self.strike_price - stock_price_at_maturity)
        self.assertEqual(self.option.payoff(stock_price_at_maturity, option_type='put'), expected_payoff)

    def test_payoff_zero(self):
        stock_price_at_maturity = 100
        expected_payoff = 0
        self.assertEqual(self.option.payoff(stock_price_at_maturity), expected_payoff)

if __name__ == '__main__':
    unittest.main()