import torch
import torch.nn as nn

from .layers import CustomLinear


class WorkloadPredictor(nn.Module):
    def __init__(self) -> None:
        super().__init__()

        self.fc1 = nn.Linear(128, 256)
        self.fc2 = CustomLinear(256, 64)
        self.fc3 = nn.Linear(64, 1)

        nn.init.kaiming_normal_(self.fc1.weight, mode="fan_in", nonlinearity="relu")
        nn.init.zeros_(self.fc1.bias)

        nn.init.xavier_uniform_(self.fc3.weight)
        nn.init.zeros_(self.fc3.bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h1 = torch.relu(self.fc1(x))
        h2 = torch.relu(self.fc2(h1))
        h3 = self.fc3(h2)
        return h3
