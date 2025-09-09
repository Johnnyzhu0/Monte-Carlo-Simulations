class Pricer:
    def __init__(self, option, stock_price, risk_free_rate, volatility, num_simulations):
        self.option = option
        self.stock_price = stock_price
        self.risk_free_rate = risk_free_rate
        self.volatility = volatility
        self.num_simulations = num_simulations

    def price_option(self):
        from gbm import GeometricBrownianMotion
        import numpy as np

        gbm = GeometricBrownianMotion(self.stock_price, self.risk_free_rate, self.volatility)
        payoffs = []
        T = self.option.maturity
        N = 252  # Number of time steps (trading days)
        dt = T / N

        for _ in range(self.num_simulations):
            _, path = gbm.simulate_path(T, dt, N)
            payoff = self.option.payoff(path[-1])
            payoffs.append(payoff)

        option_price = np.exp(-self.risk_free_rate * T) * np.mean(payoffs)
        return option_price