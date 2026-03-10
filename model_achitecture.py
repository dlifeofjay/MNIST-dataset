import torch
import torch.nn as nn


class mlp_mnist(nn.Module):
    def __init__(self, num_input, num_out, hidden):
        super().__init__()
        self.mlp = nn.Sequential(
        nn.Flatten(),
        nn.Linear(num_input, 258),
        nn.ReLU(),
        nn.Linear(258, 200),
        nn.ReLU(),
        nn.Linear(200, hidden),
        nn.ReLU(),
        nn.Linear(hidden, num_out)
        )

    def forward(self, x):
        return self.mlp(x)
        