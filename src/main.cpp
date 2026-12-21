#include <iostream>

#include <GLFW/glfw3.h>
#include <glm/glm.hpp>
#include "Input/Input.hpp"

int main()
{
    if (!glfwInit())
    {
        std::cerr << "GLFW 초기화 실패\n";
        return -1;
    }

    glfwWindowHint(GLFW_CLIENT_API, GLFW_NO_API);

    GLFWwindow* window = glfwCreateWindow(
        1280,
        720,
        "KDBEngine",
        nullptr,
        nullptr
    );

    if (!window)
    {
        glfwTerminate();
        return -1;
    }

    glm::vec3 position(0.0f, 0.0f, 0.0f);

    std::cout << "KDBEngine 시작!\n";

    Input *a = new Input();

    while (!glfwWindowShouldClose(window))
    {
        glfwPollEvents();

        if (glfwGetKey(window, GLFW_KEY_ESCAPE) == GLFW_PRESS)
        {
            glfwSetWindowShouldClose(window, true);
        }

        std::cout << "마우스 위치: (" << a->GetMouseX(window) << ", " << a->GetMouseY(window) << ")\n";

    }

    delete a;

    glfwDestroyWindow(window);
    glfwTerminate();

    return 0;
}
