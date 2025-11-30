import numpy as np
import pandas as pd

class RLTrader:
    def __init__(self, lr=0.1, gamma=0.9, eps=0.1):
        self.lr = lr
        self.gamma = gamma
        self.eps = eps
        self.Q = {}

    def get_state(self, row):
        return (int(row["regime_hmm"]), int(row["signal"]))

    def choose_action(self, state):
        if np.random.rand() < self.eps or state not in self.Q:
            return np.random.choice([-1,0,1])
        return max(self.Q[state], key=self.Q[state].get)

    def update(self, s, a, r, s2):
        if s not in self.Q:
            self.Q[s] = {a:0}
        if a not in self.Q[s]:
            self.Q[s][a] = 0
        best_future = max(self.Q.get(s2, {0:0}).values())
        self.Q[s][a] += self.lr * (r + self.gamma*best_future - self.Q[s][a])

def train(df):
    agent = RLTrader()
    pnl = df["pnl"].values
    for i in range(len(df)-1):
        s = agent.get_state(df.iloc[i])
        a = agent.choose_action(s)
        r = pnl[i]
        s2 = agent.get_state(df.iloc[i+1])
        agent.update(s, a, r, s2)
    return agent

if __name__ == "__main__":
    df = pd.read_csv("data/backtest.csv")
    agent = train(df)
    print("Learned states:", len(agent.Q))
