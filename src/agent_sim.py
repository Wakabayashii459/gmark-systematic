import numpy as np
import pandas as pd

def agent_sim(n=10000):
    mid = 100
    makers = {"buy": 50, "sell": 50}
    takers_intensity = 0.2

    mids = []

    for _ in range(n):
        # Maker provides liquidity
        makers["buy"] += np.random.randint(-2,3)
        makers["sell"] += np.random.randint(-2,3)

        # Taker consumes liquidity
        if np.random.rand() < takers_intensity:
            if np.random.rand() < 0.5:
                makers["sell"] -= 1
                mid += 0.01
            else:
                makers["buy"] -= 1
                mid -= 0.01

        mids.append(mid)

    df = pd.DataFrame({"mid":mids})
    df.to_csv("data/agent_mid.csv", index=False)
    return df

if __name__ == "__main__":
    df = agent_sim()
    print(df.head())
