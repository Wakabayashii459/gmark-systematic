import pandas as pd
import numpy as np

def generate_signals(df):
    """
    Systematic alpha combining microstructure & regime signals.
    """

    df["signal"] = 0
    long_cond = (df["ofi_ma"] > df["entry_threshold"]) & (df["vol_signal"] > 0)
    short_cond = (df["ofi_ma"] < -df["entry_threshold"]) & (df["vol_signal"] < 0)

    df.loc[long_cond, "signal"] = 1
    df.loc[short_cond, "signal"] = -1

    return df

if __name__ == "__main__":
    df = pd.read_csv("data/thresholds.csv")
    df = generate_signals(df)
    df.to_csv("data/signals.csv", index=False)
    print(df["signal"].value_counts())
