import numpy as np
import pandas as pd

def estimate_transition_matrix(states, k=3):
    P = np.zeros((k,k))
    for i in range(len(states)-1):
        P[ states[i], states[i+1] ] += 1
    # normalize rows
    P = P / P.sum(axis=1, keepdims=True)
    return P

if __name__ == "__main__":
    df = pd.read_csv("data/regimes.csv")
    s = df["regime_hmm"].values
    P = estimate_transition_matrix(s)
    print("Transition matrix:\n", P)
