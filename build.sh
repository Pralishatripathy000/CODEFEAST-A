#!/bin/bash

export CXXFLAGS="-fsanitize=address -fno-omit-frame-pointer"
export LDFLAGS="-fsanitize=address"

python - <<'PYTHON'
from torch.utils.cpp_extension import load

load(
    name="vuln_projection",
    sources=[
        "modules/custom_operator.cpp",
        "modules/kernel.cu"
    ],
    verbose=True,
    extra_cflags=[
        "-fsanitize=address",
        "-fno-omit-frame-pointer"
    ],
    extra_ldflags=[
        "-fsanitize=address"
    ]
)
PYTHON
