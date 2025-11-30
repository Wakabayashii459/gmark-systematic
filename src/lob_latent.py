import numpy as np
import pandas as pd

def simulate_lob(n=20000, latent_liquidity=200):
    mid = 100
    latent = latent_liquidity
    mids = []

    for _ in range(n):
        # latent liquidity mean-reverts
        latent += np.random.randn()*5 - 0.05*(latent - latent_liquidity)

        impact = np.random.randn() * (1/np.sqrt(latent))
        mid += impact

        mids.append(mid)

    df = pd.DataFrame({"mid":mids})
    df.to_csv("data/lob_latent.csv",index=False)
    return df

if __name__ == "__main__":
    print(simulate_lob().head())
