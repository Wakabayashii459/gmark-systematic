import numpy as np

def erlang_fill_probability(k, lam, t):
    """
    Erlang CDF = probability k events (Fills) occur by time t.
    """
    return 1 - np.sum([(np.exp(-lam*t) * (lam*t)**i / np.math.factorial(i)) for i in range(k)])

def estimate_queue_fill(lob_queue=30, arrival_lambda=3.0, cancel_lambda=1.0, horizon=1.0):
    """
    Probability queue is consumed (filled) in given horizon.
    """
    net_intensity = arrival_lambda - cancel_lambda
    k = lob_queue
    return erlang_fill_probability(k, net_intensity, horizon)

if __name__ == "__main__":
    p = estimate_queue_fill()
    print("Fill probability:", p)
