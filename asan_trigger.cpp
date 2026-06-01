
#include <iostream>
#include <cstring>

int main() {
    float scratch[32];
    float adversarial_input[1024];

    for (int i = 0; i < 1024; i++) {
        adversarial_input[i] = 1.0f;
    }

    std::cout << "Running standalone ASAN trigger..." << std::endl;
    std::cout << "Copying 1024 floats into 32-float stack buffer" << std::endl;

    std::memcpy(
        scratch,
        adversarial_input,
        1024 * sizeof(float)
    );

    std::cout << scratch[0] << std::endl;
    return 0;
}
