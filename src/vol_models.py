import numpy as np
import pandas as pd
from numba import njit

@njit
def rolling_std_numba(x, window):
    out = np.zeros_like(x)
    for i in range(len(x)):
        if i < window:
            out[i] = 0
        else:
            out[i] = np.std(x[i-window:i])
    return out

def compute_vol_forecasts(df):
    r = df["returns"].values
    df["har_vol"] = (
        pd.Series(r).rolling(5).std() * 0.4 +
        pd.Series(r).rolling(22).std() * 0.4 +
        pd.Series(r).rolling(100).std() * 0.2
    ).fillna(0)

    df["fast_vol"] = rolling_std_numba(r, 50)
    df["slow_vol"] = rolling_std_numba(r, 500)
    df["vol_signal"] = df["fast_vol"] - df["slow_vol"]
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/features.csv")
    df = compute_vol_forecasts(df)
    df.to_csv("data/vol_features.csv", index=False)
    print(df.tail())
