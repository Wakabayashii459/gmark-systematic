import numpy as np

class MarketEnv:
    def __init__(self):
        self.price = 100
        self.step_n = 0

    def step(self, maker_action, taker_action):
        """
        maker_action: adjust spread, size
        taker_action: buy/sell/hold
        """
        if taker_action == 1:
            self.price += 0.05
        elif taker_action == -1:
            self.price -= 0.05

        # maker widens spreads when volatility expected
        self.price += 0.01 * maker_action

        self.step_n += 1
        reward = taker_action * (self.price - 100)
        return self.price, reward

if __name__ == "__main__":
    env = MarketEnv()
    for i in range(10):
        p, r = env.step(maker_action=0, taker_action=1)
        print("Price:", p, "Reward:", r)
