import numpy as np
import pandas as pd

def orthogonalize_signals(df, sigs=["ofi_ma","momentum","vol_signal"]):
    X = df[sigs].values
    Q, R = np.linalg.qr(X)
    for i, s in enumerate(sigs):
        df[s+"_ortho"] = Q[:,i]
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/thresholds.csv")
    df = orthogonalize_signals(df)
    df.to_csv("data/ortho.csv",index=False)
    print(df.head())
