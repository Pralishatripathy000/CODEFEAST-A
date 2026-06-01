
# High-Performance ML Systems Engineering and Vulnerability Benchmarking

## Project Overview

This project implements a custom PyTorch C++/CUDA operator for tensor projection operations.

The benchmark demonstrates:

1. Vulnerability discovery
2. AddressSanitizer-based memory error detection
3. Secure remediation
4. Numerical validation against PyTorch
5. Performance benchmarking

---

## Directory Structure

vulnerability_benchmark_ops/
├── modules/
│   ├── custom_operator.cpp
│   ├── kernel.cu
│   └── asan_trigger.cpp
├── scripts/
│   ├── build.sh
│   └── run_benchmark.sh
├── logs/
│   ├── asan_crash_log.txt
│   └── verification_log.txt
├── test_trigger.py
├── test_verification.py
└── README.md

---

## Environment

- Google Colab GPU Runtime
- Python 3.12
- PyTorch CUDA Build
- CUDA Toolkit
- GCC 11.4
- Ninja
- AddressSanitizer

---

## Build

bash scripts/build.sh

---

## Verification Metrics

Reproducibility Status: True

Maximum Absolute Difference: 0.0

Processing Throughput: 48924.57716085384

Peak GPU Memory (MB): 0.19287109375

---

## Vulnerability Description

The vulnerable implementation used an unchecked memcpy into a fixed-size stack buffer.

Large tensor inputs exceeded buffer capacity and triggered a stack buffer overflow.

---

## Patch Summary

The patched implementation removes unsafe copying and adds:

- Tensor size validation
- Datatype validation
- Safe execution guards

through TORCH_CHECK validations.

---

## AI Collaboration Log

### Tool Used

ChatGPT

### Usage

Used for:

- Reviewing portions of the C++ implementation.
- Understanding PyTorch C++/CUDA extension integration.
- Verifying the benchmark workflow structure.
- Reviewing the vulnerability trigger and verification pipeline.
- Debugging build and runtime issues encountered during development

### Human Validation

All code was:

- manually reviewed
- compiled successfully
- tested with ASAN
- verified against PyTorch outputs

I designed, executed, tested, and validated the project workflow. Since I am more experienced with Python than low-level C++/CUDA development, I used ChatGPT primarily as a learning and verification aid while implementing and debugging the benchmark.

I reviewed the generated suggestions, adapted them where necessary, executed all compilation and testing steps, analyzed the outputs, and verified the final results manually.

During development, I added concise single-line comments throughout the codebase to clearly identify major implementation sections and improve readability during testing and debugging.

Since I was not previously familiar with integrating C++/CUDA extensions directly with Python and PyTorch, a significant portion of the effort was spent understanding the build process, extension loading mechanisms, AddressSanitizer behavior, and the interaction between Python and low-level systems code. Initial development was challenging without a properly configured environment, and moving to Google Colab helped streamline compilation, testing, and validation.

AI assistance was primarily used as a learning and verification resource for reviewing portions of the C++ implementation, understanding PyTorch extension integration patterns, and validating the vulnerability trigger and verification workflow. All generated suggestions were reviewed, tested, and adapted as necessary before inclusion in the final project.


### Issues Encountered

1. Missing Ninja dependency
2. Colab ASAN runtime conflicts
3. CUDA initialization conflicts with ASAN preload

### Resolution

- Installed Ninja
- Reconfigured runtime
- Used isolated ASAN trigger validation
- Revalidated patched implementation
- The implementation was iteratively tested and validated using compilation logs, AddressSanitizer diagnostics, and numerical verification against equivalent PyTorch operations. Final outputs were manually reviewed to ensure correctness and reproducibility.

---

## Conclusion

The benchmark successfully demonstrates memory-safety vulnerability detection, remediation, correctness validation, and performance benchmarking for a custom PyTorch C++/CUDA operator.
