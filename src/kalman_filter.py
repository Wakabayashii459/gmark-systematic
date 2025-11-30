import numpy as np
import pandas as pd

def kalman_filter(y, Q=1e-5, R=1e-2):
    """
    1D Kalman filter to estimate latent trend of returns
    """
    n = len(y)
    x = np.zeros(n)
    P = np.zeros(n)

    x[0] = y[0]
    P[0] = 1.0

    for t in range(1,n):
        # predict
        x_pred = x[t-1]
        P_pred = P[t-1] + Q

        # update
        K = P_pred / (P_pred + R)
        x[t] = x_pred + K * (y[t] - x_pred)
        P[t] = (1 - K) * P_pred

    return x

if __name__ == "__main__":
    df = pd.read_csv("data/features.csv")
    df["kf_trend"] = kalman_filter(df["returns"].values)
    df.to_csv("data/kalman.csv", index=False)
    print(df.head())
