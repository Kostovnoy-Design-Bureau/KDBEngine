#pragma once

class Engine
{ 
public:
    Engine();
    ~Engine();

    bool Initialize();
    void Run();
    void Shutdown();

private:
    bool m_isRunning = false;
};