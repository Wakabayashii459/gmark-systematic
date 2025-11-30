import numpy as np

def simulate_pde_impact(T=1.0, N=200, mu=0, sigma=0.2, eta=0.05):
    dt = T/N
    price = 100
    q = 1   # trading rate
    prices = []

    for t in range(N):
        diffusion = sigma * np.sqrt(dt) * np.random.randn()
        drift = mu * dt
        impact = -eta * q * dt
        price += drift + diffusion + impact
        prices.append(price)

    return np.array(prices)

if __name__ == "__main__":
    p = simulate_pde_impact()
    print("End price:", p[-1])
