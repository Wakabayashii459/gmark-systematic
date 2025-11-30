import pandas as pd
import numpy as np

def simulate_microstructure(n=50000):
    """
    Simulated microstructure feed:
    midprice, bid, ask, spread, orderflow imbalance, volatility.
    """

    mid = np.cumsum(np.random.normal(0, 0.02, n)) + 100
    spread = np.random.uniform(0.01, 0.05, n)
    bid = mid - spread/2
    ask = mid + spread/2

    # OFI = (bid_size_change - ask_size_change)
    ofi = np.random.normal(0, 1, n)

    vol = pd.Series(mid).rolling(200).std().fillna(0)

    df = pd.DataFrame({
        "mid": mid,
        "bid": bid,
        "ask": ask,
        "spread": spread,
        "ofi": ofi,
        "vol": vol
    })
    df.to_csv("data/micro.csv", index=False)
    return df

if __name__ == "__main__":
    df = simulate_microstructure()
    print(df.head())
