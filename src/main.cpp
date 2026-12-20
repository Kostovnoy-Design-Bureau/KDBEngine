
#include <iostream>

#include <GLFW/glfw3.h>
#include <glm/glm.hpp>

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
        "MiniEngine",
        nullptr,
        nullptr
    );

    if (!window)
    {
        glfwTerminate();
        return -1;
    }

    glm::vec3 position(0.0f, 0.0f, 0.0f);

    std::cout << "MiniEngine 시작!\n";

    while (!glfwWindowShouldClose(window))
    {
        glfwPollEvents();

        if (glfwGetKey(window, GLFW_KEY_ESCAPE) == GLFW_PRESS)
        {
            glfwSetWindowShouldClose(window, true);
        }
    }

    glfwDestroyWindow(window);
    glfwTerminate();

    return 0;
}
