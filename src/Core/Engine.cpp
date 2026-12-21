#include "Engine/Core/Engine.hpp"

#include <GLFW/glfw3.h>
#include <glm/glm.hpp>

Engine::Engine()
{
}

Engine::~Engine()
{
    Shutdown();
}

bool Engine::Initialize()
{
    if (!glfwInit())
    {
        return false;
    }

    m_isRunning = true;

    return true;
}

void Engine::Run()
{
    while (m_isRunning)
    {
        glfwPollEvents();

        // 나중에 Input, Scene, Renderer 추가
    }
}

void Engine::Shutdown()
{
    if (!m_isRunning)
    {
        return;
    }

    m_isRunning = false;
    glfwTerminate();
}