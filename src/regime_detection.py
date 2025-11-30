import pandas as pd
import numpy as np
from hmmlearn.hmm import GaussianHMM
from sklearn.cluster import KMeans

def hmm_regimes(df, n_states=3):
    X = df[["returns","vol_short","ofi"]].values
    model = GaussianHMM(n_components=n_states, covariance_type="full", n_iter=200)
    model.fit(X)
    df["regime_hmm"] = model.predict(X)
    return df, model

def kmeans_regimes(df, k=3):
    X = df[["vol_ratio","ofi_ma","momentum"]].values
    km = KMeans(n_clusters=k, random_state=42)
    df["regime_kmeans"] = km.fit_predict(X)
    return df, km

if __name__ == "__main__":
    df = pd.read_csv("data/vol_features.csv")
    df, hmm = hmm_regimes(df)
    df, km = kmeans_regimes(df)
    df.to_csv("data/regimes.csv", index=False)
    print(df["regime_hmm"].value_counts())
