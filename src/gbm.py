class GeometricBrownianMotion:
    def __init__(self, S0, mu, sigma):
        self.S0 = S0  # Initial stock price
        self.mu = mu  # Expected return
        self.sigma = sigma  # Volatility

    def simulate_path(self, T, dt, N):
        """Simulate a single price path using Geometric Brownian Motion."""
        import numpy as np

        # Time array
        t = np.linspace(0, T, N)
        # Brownian motion increments
        dB = np.random.normal(0, np.sqrt(dt), N)
        # Cumulative sum to simulate the Brownian motion
        B = np.cumsum(dB)
        # Geometric Brownian motion formula
        S = self.S0 * np.exp((self.mu - 0.5 * self.sigma**2) * t + self.sigma * B)
        
        return t, S