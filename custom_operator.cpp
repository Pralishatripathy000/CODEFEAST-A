
#include <torch/extension.h>
#include <vector>
#include <cstring>

torch::Tensor projection_cuda(torch::Tensor input, torch::Tensor weight);

torch::Tensor safe_projection(torch::Tensor input, torch::Tensor weight) {

    TORCH_CHECK(
        input.numel() == weight.numel(),
        "Input and weight must have identical element counts"
    );

    TORCH_CHECK(
        input.scalar_type() == torch::kFloat,
        "Only float32 tensors supported"
    );

    return projection_cuda(input, weight);
}

PYBIND11_MODULE(TORCH_EXTENSION_NAME, m) {
    m.def("forward", &safe_projection, "Safe Projection");
}
