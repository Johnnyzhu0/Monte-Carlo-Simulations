import numpy as np
from scipy.stats import norm
class EuropeanOption:
    def __init__(self, strike_price, maturity):
        self.strike_price = strike_price
        self.maturity = maturity
        """
        self.gamma = 0.0  # Placeholder for gamma, can be set later
        self.vega = 0.0   # Placeholder for vega, can be set later
        self.theta = 0.0 # Placeholder for theta, can be set later
        self.delta = 0.0  # Placeholder for delta, can be set later
        self.rho = 0.0    # Placeholder for rho, can be set later """


    def payoff(self, final_price):
        return max(final_price - self.strike_price, 0)
"""
    def set_greeks(self, gamma, vega, theta, delta, rho):
        self.gamma = gamma
        self.vega = vega
        self.theta = theta
        self.delta = delta
        self.rho = rho
    def get_greeks(self):
        return {
            'gamma': self.gamma,
            'vega': self.vega,
            'theta': self.theta,
            'delta': self.delta,
            'rho': self.rho
        }
    """
def black_scholes_price(self, spot_price, volatility, risk_free_rate, option_type = 'call'):
    """Calculate the Black-Scholes price of the European call option."""
    S = spot_price
    K = self.strike_price
    T = self.maturity
    r = risk_free_rate
    sigma = volatility
    d1 = (np.log(S / K) + (r + 0.5 * sigma **2) * T) / (sigma * np.sqrt(r))
    d2 = d1 - sigma * np.sqrt(r)
    if option_type == 'put':
        price = (K * np.exp(-r * self.maturity) * norm.cdf(-d2) - S * norm.cdf(-d1))
    if option_type == 'call':
        price = (S * norm.cdf(d1) - K * np.exp(-r * self.maturity) * norm.cdf(d2))
    else:
        raise ValueError("option_type must be 'call' or 'put'")
        return price

    def __repr__(self):
        return f"EuropeanOption(strike_price={self.strike_price}, maturity={self.maturity})"
    """
class AsianOption:
    def __init__(self, strike_price, maturity):
        self.strike_price = strike_price
        self.maturity = maturity

    def payoff(self, average_price):
        return max(average_price - self.strike_price, 0)

    def price(self, spot_price, volatility, risk_free_rate, num_simulations, gbm_model):
        Price the Asian option using Monte Carlo simulation.
        payoffs = []
        N = 252 # Number of tiemes aka days and basically one year since 250-252 trading days in a year
        T = self.maturity
        dt = T / N
        for _ in range(num_simulations):
            t, S = gbm_model.simulate_path(T, dt, N)
            average_price = np.mean(S)
            payoff = self.payoff(average_price)
            payoffs.append(payoff)
        discounted_payoff = np.exp(-risk_free_rate * T) * np.mean(payoffs)
        return discounted_payoff
    def __repr__(self):
        return f"AsianOption(strike_price={self.strike_price}, maturity={self.maturity})"
class BarrierOption:
    def __init__(self, strike_price, maturity, barrier, option_type='up-and-out'):
        self.strike_price = strike_price
        self.maturity = maturity
        self.barrier = barrier
        self.option_type = option_type  # 'up-and-out' or 'down-and-out'

    def payoff(self, final_price, path):
        if self.option_type == 'up-and-out':
            if max(path) >= self.barrier:
                return 0
        elif self.option_type == 'down-and-out':
            if min(path) <= self.barrier:
                return 0
        return max(final_price - self.strike_price, 0)
"""
    def __repr__(self):
        return f"BarrierOption(strike_price={self.strike_price}, maturity={self.maturity}, barrier={self.barrier}, option_type={self.option_type})"
