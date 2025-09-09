import unittest
from src.gbm import GeometricBrownianMotion

class TestGeometricBrownianMotion(unittest.TestCase):

    def setUp(self):
        self.s0 = 100  # Initial stock price
        self.mu = 0.05  # Drift
        self.sigma = 0.2  # Volatility
        self.dt = 1/252  # Time increment (daily)
        self.T = 1  # Time horizon (1 year)
        self.n_steps = int(self.T / self.dt)  # Number of steps
        self.gbm = GeometricBrownianMotion(self.s0, self.mu, self.sigma, self.dt)

    def test_simulate_path_length(self):
        path = self.gbm.simulate_path(self.n_steps)
        self.assertEqual(len(path), self.n_steps + 1)

    def test_simulate_path_initial_value(self):
        path = self.gbm.simulate_path(self.n_steps)
        self.assertEqual(path[0], self.s0)

    def test_simulate_path_non_negative(self):
        path = self.gbm.simulate_path(self.n_steps)
        self.assertTrue(all(price >= 0 for price in path))

if __name__ == '__main__':
    unittest.main()