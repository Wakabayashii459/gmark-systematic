import numpy as np

def simulate_hawkes(mu=0.5, alpha=0.8, beta=1.5, T=1000):
    """
    Simulate Hawkes process order arrivals using thinning.
    """
    events = []
    t = 0

    while t < T:
        lam = mu + alpha * np.sum(np.exp(-beta * (t - np.array(events))))
        u = np.random.rand()
        dt = -np.log(u) / lam
        t += dt

        D = np.random.rand()
        if D <= (mu / lam):
            events.append(t)

    return np.array(events)

if __name__ == "__main__":
    e = simulate_hawkes()
    print("Events:", len(e))
