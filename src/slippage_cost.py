import numpy as np

def slippage(volume, gamma=0.1, alpha=1.5):
    return gamma * (np.abs(volume)**alpha)

if __name__ == "__main__":
    print(slippage(100))
