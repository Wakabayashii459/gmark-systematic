import pandas as pd
import numpy as np

def compute_features(df):
    df["microprice"] = (df["bid"]*df["ask"]) / (df["bid"] + df["ask"])
    df["returns"] = np.log(df["mid"]).diff().fillna(0)
    df["vol_short"] = df["returns"].rolling(50).std().fillna(0)
    df["vol_long"] = df["returns"].rolling(500).std().fillna(0)
    df["vol_ratio"] = df["vol_short"] / (df["vol_long"] + 1e-9)
    df["ofi_ma"] = df["ofi"].rolling(100).mean().fillna(0)
    df["momentum"] = df["mid"].diff(20).fillna(0)
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/micro.csv")
    df = compute_features(df)
    df.to_csv("data/features.csv", index=False)
    print(df.head())
