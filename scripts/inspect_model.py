import torch

from predictive_scheduler.predictor.layers import CustomLinear
from predictive_scheduler.predictor.model import WorkloadPredictor

layer = CustomLinear(256, 64)

print(layer.weight.shape)
print(layer.bias.shape)
print(layer.scale)
print(layer.scale.shape)

print(dict(layer.named_parameters()).keys())
print(dict(layer.named_buffers()).keys())
print(layer.state_dict().keys())
model = WorkloadPredictor()

print(model)

x = torch.randn(32, 128)

output = model(x)

print(output.shape)
print(output[:5])

for name, param in model.named_parameters():
    print(name, param.shape, param.numel())

print("\nParameters")

for name, param in model.named_parameters():
    print(name, param.shape, param.requires_grad, param.is_leaf)

print("\nBuffers")

for name, buffer in model.named_buffers():
    print(name, buffer, buffer.requires_grad)

print("\nState dictionary")

print(model.state_dict().keys())

loss = output.square().mean()

print(loss)
print(loss.shape)
print(loss.grad_fn)

loss.backward()

for name, param in model.named_parameters():
    grad = param.grad

    if grad is None:
        print(name, "Missing gradient")
        continue

    print(
        name,
        "shape:",
        grad.shape,
        "mean:",
        grad.mean().item(),
        "std:",
        grad.std(correction=0).item(),
        "norm:",
        grad.norm().item(),
        "finite:",
        torch.isfinite(grad).all().item(),
    )
