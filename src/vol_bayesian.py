import numpy as np
import pandas as pd

def bayesian_vol(returns, alpha_prior=2.0, beta_prior=0.1):
    """
    Bayesian posterior over sigma^2 using inverse-gamma conjugacy.
    """
    n = len(returns)
    ssq = np.sum(returns**2)

    alpha_post = alpha_prior + n/2
    beta_post = beta_prior + ssq/2

    # posterior mean of sigma^2
    sigma2 = beta_post / (alpha_post - 1)
    return np.sqrt(sigma2)

if __name__ == "__main__":
    df = pd.read_csv("data/features.csv")
    r = df["returns"].dropna().values
    sigma = bayesian_vol(r[-200:])
    print("Posterior Bayesian sigma:", sigma)
