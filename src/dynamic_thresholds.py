import numpy as np
import pandas as pd

def dynamic_thresholds(df):
    """
    Adaptive thresholds for entry based on vol + regime.
    """
    thresh = []
    for i in range(len(df)):
        regime = df["regime_hmm"].iloc[i]
        vol = df["vol_short"].iloc[i]
        base = 0.05

        if regime == 0:      # calm
            adj = base
        elif regime == 1:    # trending
            adj = base * 0.5
        else:                # high vol
            adj = base * 2

        adj *= (1 + vol*10)
        thresh.append(adj)

    df["entry_threshold"] = thresh
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/regimes.csv")
    df = dynamic_thresholds(df)
    df.to_csv("data/thresholds.csv", index=False)
    print(df[["entry_threshold"]].head())
