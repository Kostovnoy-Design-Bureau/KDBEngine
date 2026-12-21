cmake_minimum_required(VERSION 3.25)

project(KDBEngine VERSION 0.1.0 LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(KDB_USE_IMGUI "Dear ImGui 사용" OFF)
option(KDB_USE_FASTGLTF "fastgltf 사용" OFF)
option(KDB_USE_JOLT "Jolt Physics 사용" OFF)

add_executable(KDBEngine
    src/main.cpp
    src/Core/Engine.cpp
)

target_include_directories(KDBEngine PRIVATE
    ${PROJECT_SOURCE_DIR}/include
)

include(cmake/Dependencies.cmake)
