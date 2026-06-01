
#include <torch/extension.h>
#include <cuda.h>
#include <cuda_runtime.h>

__global__ void projection_kernel(
    const float* input,
    const float* weight,
    float* output,
    int64_t n
){
    int idx = blockIdx.x * blockDim.x + threadIdx.x;

    if (idx < n){
        output[idx] = input[idx] * weight[idx];
    }
}

torch::Tensor projection_cuda(
    torch::Tensor input,
    torch::Tensor weight
){

    auto output = torch::zeros_like(input);

    int64_t n = input.numel();

    int threads = 256;
    int blocks = (n + threads - 1) / threads;

    projection_kernel<<<blocks, threads>>>(
        input.data_ptr<float>(),
        weight.data_ptr<float>(),
        output.data_ptr<float>(),
        n
    );

    return output;
}
