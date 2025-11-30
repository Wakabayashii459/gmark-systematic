import torch
import torch.nn as nn

class LSTMVol(nn.Module):
    def __init__(self, input_dim=1, hidden=32):
        super().__init__()
        self.lstm = nn.LSTM(input_dim, hidden, batch_first=True)
        self.fc = nn.Linear(hidden, 1)

    def forward(self, x):
        h, _ = self.lstm(x)
        out = self.fc(h[:,-1,:])
        return out
