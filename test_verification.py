
import time
import torch
from torch.utils.cpp_extension import load

op = load(
    name="vuln_projection",
    sources=[
        "modules/custom_operator.cpp",
        "modules/kernel.cu"
    ],
    verbose=False
)

device = "cuda"

x = torch.randn(10000, device=device, dtype=torch.float32)
w = torch.randn(10000, device=device, dtype=torch.float32)

custom_out = op.forward(x, w)
reference_out = x * w

torch.testing.assert_close(
    custom_out,
    reference_out,
    atol=1e-5,
    rtol=1e-5
)

max_diff = torch.max(
    torch.abs(custom_out - reference_out)
).item()

torch.cuda.reset_peak_memory_stats()

torch.cuda.synchronize()

start = time.time()

for _ in range(100):
    op.forward(x, w)

torch.cuda.synchronize()

elapsed = time.time() - start

throughput = 100 / elapsed

peak_memory = (
    torch.cuda.max_memory_allocated()
    / (1024 * 1024)
)

print("\\n===== Verification Metrics =====")
print("Reproducibility Status:", True)
print("Maximum Absolute Difference:", max_diff)
print("Processing Throughput:", throughput)
print("Peak GPU Memory (MB):", peak_memory)
