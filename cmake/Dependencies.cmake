set(EXT ${PROJECT_SOURCE_DIR}/external)

# GLFW
set(GLFW_BUILD_DOCS OFF CACHE BOOL "" FORCE)
set(GLFW_BUILD_TESTS OFF CACHE BOOL "" FORCE)
set(GLFW_BUILD_EXAMPLES OFF CACHE BOOL "" FORCE)
add_subdirectory(${EXT}/glfw EXCLUDE_FROM_ALL)

# GLM
add_subdirectory(${EXT}/glm EXCLUDE_FROM_ALL)

# wgpu-native (미리 빌드된 파일)
add_library(wgpu SHARED IMPORTED)
set_target_properties(wgpu PROPERTIES
    IMPORTED_LOCATION ${EXT}/wgpu/lib/libwgpu_native.so
    IMPORTED_NO_SONAME TRUE
    INTERFACE_INCLUDE_DIRECTORIES ${EXT}/wgpu/include
)

target_link_libraries(KDBEngine PRIVATE glfw glm::glm wgpu)

if(KDB_USE_IMGUI)
    add_library(imgui STATIC
        ${EXT}/imgui/imgui.cpp
        ${EXT}/imgui/imgui_draw.cpp
        ${EXT}/imgui/imgui_tables.cpp
        ${EXT}/imgui/imgui_widgets.cpp
        ${EXT}/imgui/backends/imgui_impl_glfw.cpp
        ${EXT}/imgui/backends/imgui_impl_wgpu.cpp
    )
    target_include_directories(imgui PUBLIC ${EXT}/imgui ${EXT}/imgui/backends)
    target_compile_definitions(imgui PUBLIC IMGUI_IMPL_WEBGPU_BACKEND_WGPU)
    target_link_libraries(imgui PUBLIC glfw wgpu)
    target_link_libraries(KDBEngine PRIVATE imgui)
endif()

if(KDB_USE_FASTGLTF)
    add_subdirectory(${EXT}/fastgltf EXCLUDE_FROM_ALL)
    target_link_libraries(KDBEngine PRIVATE fastgltf::fastgltf)
endif()

if(KDB_USE_JOLT)
    # 구형 저전력 CPU에서도 실행되도록 최신 CPU 명령어를 끕니다.
    foreach(feature AVX AVX2 AVX512 F16C FMADD LZCNT TZCNT)
        set(USE_${feature} OFF CACHE BOOL "" FORCE)
    endforeach()
    set(INTERPROCEDURAL_OPTIMIZATION OFF CACHE BOOL "" FORCE)
    add_subdirectory(${EXT}/JoltPhysics/Build EXCLUDE_FROM_ALL)
    target_link_libraries(KDBEngine PRIVATE Jolt)
endif()
