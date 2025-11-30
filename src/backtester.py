import pandas as pd
import numpy as np

def backtest(df):
    df["pnl"] = df["signal"].shift(1) * (df["mid"].diff())
    df["pnl"].fillna(0, inplace=True)
    df["cum_pnl"] = df["pnl"].cumsum()
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/execution.csv")
    df = backtest(df)
    df.to_csv("data/backtest.csv", index=False)
    print(df[["cum_pnl"]].tail())
