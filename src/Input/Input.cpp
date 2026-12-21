#include "Input/Input.hpp"

Input::Input()
{

}

Input::~Input()
{

}

bool Input::IsKeyPressed(GLFWwindow *window, int key)
{
    return glfwGetKey(window, key) == GLFW_PRESS;
}

bool Input::IsMouseButtonPressed(GLFWwindow *window, int button)
{
    return glfwGetMouseButton(window, button) == GLFW_PRESS;
}

double Input::GetMouseX(GLFWwindow *window)
{
    glfwGetCursorPos(window, &m_mouseX, &m_mouseY);
    return m_mouseX;
}

double Input::GetMouseY(GLFWwindow *window)
{
    glfwGetCursorPos(window, &m_mouseX, &m_mouseY);
    return m_mouseY;
}

void Input::Update()
{

}