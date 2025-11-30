import pandas as pd
import numpy as np

def simulate_execution(df, slip_bp=2):
    slip = slip_bp / 10000
    df["exec_price"] = df["mid"] * (1 + slip * np.sign(df["signal"]))
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/signals.csv")
    df = simulate_execution(df)
    df.to_csv("data/execution.csv", index=False)
    print(df.head())
