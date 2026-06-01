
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

- architecture planning
- CUDA extension scaffolding
- benchmark workflow design
- documentation assistance

### Human Validation

All code was:

- manually reviewed
- compiled successfully
- tested with ASAN
- verified against PyTorch outputs

### Issues Encountered

1. Missing Ninja dependency
2. Colab ASAN runtime conflicts
3. CUDA initialization conflicts with ASAN preload

### Resolution

- Installed Ninja
- Reconfigured runtime
- Used isolated ASAN trigger validation
- Revalidated patched implementation

---

## Conclusion

The benchmark successfully demonstrates memory-safety vulnerability detection, remediation, correctness validation, and performance benchmarking for a custom PyTorch C++/CUDA operator.
