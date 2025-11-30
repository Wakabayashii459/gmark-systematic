import numpy as np
import pandas as pd

def simulate_ticks(n=20000):
    """
    Queue-based LOB simulation:
      - arrivals
      - cancellations
      - spread jumps
      - market order impact
    """
    mid = 100
    bid_queue = 50
    ask_queue = 50
    spread = 0.02

    mids, bids, asks, ofi = [], [], [], []

    for _ in range(n):
        event = np.random.choice(["limit", "cancel", "mo"], p=[0.5,0.3,0.2])

        if event=="limit":
            if np.random.rand() < 0.5:
                bid_queue += np.random.randint(1,5)
            else:
                ask_queue += np.random.randint(1,5)

        elif event=="cancel":
            if np.random.rand() < 0.5:
                bid_queue = max(0, bid_queue - np.random.randint(1,5))
            else:
                ask_queue = max(0, ask_queue - np.random.randint(1,5))

        else: # market order
            if np.random.rand() < 0.5:
                # buy market order hits ask
                ask_queue -= np.random.randint(1,5)
                mid += spread/2
            else:
                bid_queue -= np.random.randint(1,5)
                mid -= spread/2

        mids.append(mid)
        bids.append(mid - spread/2)
        asks.append(mid + spread/2)
        ofi.append(bid_queue - ask_queue)

    df = pd.DataFrame({"mid":mids,"bid":bids,"ask":asks,"ofi":ofi})
    df.to_csv("data/ticks.csv",index=False)
    return df

if __name__ == "__main__":
    df = simulate_ticks()
    print(df.head())
