# Monte Carlo Pricer for European Options

This project implements a Monte Carlo pricer for European and path-independent options using the Geometric Brownian motion model. The pricer simulates the price paths of the underlying asset and calculates the option prices based on these simulations.

## Project Structure

```
monte-carlo-pricer
├── src
│   ├── main.py          # Entry point of the application
│   ├── pricer.py        # Contains the Pricer class for option pricing
│   ├── gbm.py           # Contains the GeometricBrownianMotion class for path simulation
│   ├── options.py       # Contains the EuropeanOption class for option properties and payoff
│   └── utils.py         # Utility functions for calculations
├── tests
│   ├── test_pricer.py   # Unit tests for the Pricer class
│   ├── test_gbm.py      # Unit tests for the GeometricBrownianMotion class
│   └── test_options.py   # Unit tests for the EuropeanOption class
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd monte-carlo-pricer
pip install -r requirements.txt
```

## Usage

To run the Monte Carlo pricer, execute the following command:

```bash
python src/main.py
```

This will initialize the pricer and run simulations for the European options.

## Testing

To run the unit tests, use the following command:

```bash
pytest
```

This will execute all the tests in the `tests` directory to ensure the correctness of the implementation.

```
To-Do:

Developing a markov switching chain that incorprates draft to my GBM to simulate economic upturns and downturns

Use option greeks to theoretically price the different models and compare and contrast it with the theoretical values and create a new math model to backtest

Incorporate a pulling system using Y-finance where it doesn't require for you to manually enter values