# filepath: /monte-carlo-pricer/monte-carlo-pricer/src/main.py

import numpy as np
from pricer import Pricer
from options import EuropeanOption

def main():
    # Parameters for the option
    strike_price = 100
    maturity = 1
    spot_price = 100
    risk_free_rate = 0.02
    volatility = 0.2
    num_simulations = 1000
    
    # Create an instance of the European option
    option = EuropeanOption(strike_price=strike_price, maturity=maturity)

    # Create an instance of the pricer
    pricer = Pricer(option=option, stock_price=spot_price, risk_free_rate=risk_free_rate, volatility=volatility, num_simulations=num_simulations)

    # Price the option using Monte Carlo simulations
    option_price = pricer.price_option()

    print(f"The estimated price of the European option is: {option_price:.2f}")

if __name__ == "__main__":
    main()