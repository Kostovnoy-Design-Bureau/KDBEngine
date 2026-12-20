
cmake_minimum_required(VERSION 3.25)

project(MiniEngine
    VERSION 0.1.0
    LANGUAGES CXX
)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(glfw3 3.3 REQUIRED)
find_package(glm CONFIG REQUIRED)

add_executable(KDBEngine
    src/main.cpp
    src/Core/Engine.cpp
)

target_include_directories(KDBEngine PRIVATE
    ${PROJECT_SOURCE_DIR}/include
)

target_link_libraries(KDBEngine PRIVATE
    glfw
    glm::glm
)
