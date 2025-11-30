import numpy as np
import pandas as pd

def twap(df, slices=20):
    n = len(df)
    slice_size = n // slices
    exec_prices = []

    for i in range(slices):
        chunk = df["mid"].iloc[i*slice_size:(i+1)*slice_size]
        exec_prices.append(chunk.mean())

    return exec_prices

def vwap(df, volume_col="ofi"):
    w = np.abs(df[volume_col])
    return np.average(df["mid"], weights=w)

def pov(df, participation=0.1):
    volume = np.abs(df["ofi"])
    execute_amount = participation * volume
    exec_price = np.average(df["mid"], weights=execute_amount)
    return exec_price
