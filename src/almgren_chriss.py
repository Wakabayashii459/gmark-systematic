import numpy as np

def almgren_chriss(X, T, sigma, eta, lam):
    """
    Optimal execution trajectory under Almgren-Chriss.
    """
    N = T
    dt = 1/N

    k = np.sqrt(lam / eta)
    A = X / (np.sinh(k*T))
    x = [X]

    for t in range(1, N+1):
        xt = A * np.sinh(k*(T - t*dt))
        x.append(xt)

    return np.array(x)

if __name__ == "__main__":
    x = almgren_chriss(1000, 50, sigma=0.2, eta=0.1, lam=0.5)
    print("Start, mid, end:", x[0], x[25], x[-1])
