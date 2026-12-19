import torch


def test_cpu_autograd() -> None:
    x = torch.tensor([2.0, -3.0], device="cpu", requires_grad=True)
    x.square().sum().backward()
    torch.testing.assert_close(x.grad, torch.tensor([4.0, -6.0]))
