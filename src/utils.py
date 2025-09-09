def generate_random_numbers(size):
    import numpy as np
    return np.random.normal(size=size)

def calculate_mean(values):
    return sum(values) / len(values)

def calculate_standard_deviation(values):
    mean = calculate_mean(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    return variance ** 0.5

def discount_cash_flow(cash_flow, rate, time):
    return cash_flow / (1 + rate) ** time