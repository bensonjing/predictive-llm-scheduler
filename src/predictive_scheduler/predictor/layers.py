import torch
import torch.nn as nn


class CustomLinear(nn.Module):
    scale: torch.Tensor

    def __init__(self, in_features: int, out_features: int, scale: float = 1.0):
        super().__init__()

        self.weight = nn.Parameter(torch.empty(out_features, in_features))
        self.bias = nn.Parameter(torch.zeros(out_features))
        self.register_buffer("scale", torch.tensor(scale, dtype=torch.float32))

        nn.init.kaiming_normal_(self.weight, mode="fan_in", nonlinearity="relu")

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.scale * (x @ self.weight.T + self.bias)
