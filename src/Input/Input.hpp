#pragma once

#include <GLFW/glfw3.h>

class Input
{
public:
    // 생성자와 소멸자
    Input();
    ~Input();
    // 입력 초기화


    // 입력 업데이트


    // 입력 상태 확인
    bool IsKeyPressed(GLFWwindow *window, int key);
    bool IsMouseButtonPressed(GLFWwindow *window, int button);

    double GetMouseX(GLFWwindow *window);
    double GetMouseY(GLFWwindow *window);

    void Update();
private:
    GLFWwindow* m_window; 
    double m_mouseX;
    double m_mouseY;
    std::array<bool, GLFW_KEY_LAST + 1> m_keyPressedNow{};
    std::array<bool, GLFW_KEY_LAST + 1> m_keyPressedBefore{};
}