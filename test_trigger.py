
import torch
from torch.utils.cpp_extension import load

op = load(
    name="vuln_projection",
    sources=[
        "modules/custom_operator.cpp",
        "modules/kernel.cu"
    ],
    verbose=False,
    extra_cflags=[
        "-fsanitize=address",
        "-fno-omit-frame-pointer"
    ],
    extra_ldflags=[
        "-fsanitize=address"
    ]
)

x = torch.ones(1024, dtype=torch.float32)
w = torch.ones(1024, dtype=torch.float32)

print("Running adversarial CPU tensor trigger...")
print("Input elements:", x.numel())

op.forward(x, w)
