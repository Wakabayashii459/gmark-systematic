import numpy as np
from numba import njit, prange

@njit(parallel=True)
def simulate_paths_numba(n_paths, n_steps, mu, sigma, dt):
    out = np.zeros((n_paths, n_steps))
    for i in prange(n_paths):
        price = 100.0
        for t in range(n_steps):
            price *= np.exp((mu - 0.5 * sigma * sigma) * dt +
                            sigma * np.sqrt(dt) * np.random.normal())
            out[i, t] = price
    return out

if __name__ == "__main__":
    paths = simulate_paths_numba(5000, 1000, 0.0, 0.2, 1/252/24)
    print("Simulated:", paths.shape)
