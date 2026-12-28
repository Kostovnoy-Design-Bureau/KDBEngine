[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)

# KDBEngine 개발 지침서
 
> C++ 초보 개발자를 위한 3D 게임 엔진 개발 목표, 규칙, 개발 환경 및 라이브러리 사용 설명서
 
- 프로젝트명: KDBEngine
- 개발 언어: C++20
- 개발 환경: Fedora Linux
- 빌드 시스템: CMake + Ninja
- 그래픽 API: wgpu-native
- 개발 방향: 가볍고 모듈화된 3D 엔진
 
## 빠른 시작
 
현재 단계는 **1단계 (창 열고 닫기)** 입니다. 프로젝트 루트에서 실행하고, 처음에는 `0`번을 고릅니다.
 
```bash
python3 tools/manage.py
```
 
- `tools/manage.py`는 Debian/Ubuntu(`apt`) 기준입니다. 본문의 `dnf` 명령은 Fedora용입니다.
- GLFW와 GLM은 `external/`의 서브모듈을 사용합니다. 본문 8.2의 `find_package` 예시는 기본 설명용입니다.
- 참고 링크는 [14. 참고 문서](#14-참고-문서)에 있습니다.
 
---
 
# 1. 프로젝트의 목표
 
## 1.1 KDBEngine이란?
 
KDBEngine은 C++로 직접 개발하는 경량 3D 게임 엔진이다.
 
Unity나 Unreal Engine처럼 거대한 기능을 한꺼번에 구현하는 것이 아니라, 엔진의 기본 구조를 직접 이해하고 필요한 기능을 하나씩 추가하는 것을 목표로 한다.
 
개발자는 C++ 초보자이므로 복잡한 기능을 한 번에 구현하지 않는다.
 
기초적인 창 생성부터 시작하여 렌더링, 3D 객체, 카메라, 입력 시스템, 씬 관리 순서로 개발한다.
 
## 1.2 핵심 개발 목표
 
다음 기능을 단계적으로 구현한다.
 
- [ ] 프로그램 초기화 및 종료
- [ ] 게임 창 생성
- [ ] 키보드와 마우스 입력
- [ ] GPU 초기화 및 렌더링
- [ ] 3D 삼각형 렌더링
- [ ] 큐브 렌더링
- [ ] 3D 객체의 위치, 회전, 크기 조절
- [ ] 카메라 시스템
- [ ] 씬(Scene) 관리
- [ ] 3D 모델 불러오기
- [ ] 텍스처 적용
- [ ] 조명 시스템
- [ ] 간단한 물리 시스템
- [ ] 개발자용 디버그 UI
 
## 1.3 개발 철학
 
1. 기능을 작게 나누어 구현한다.
2. C++의 클래스와 객체지향 프로그래밍을 적극적으로 활용한다.
3. 렌더링 코드와 게임 로직을 분리한다.
4. 외부 라이브러리를 무분별하게 추가하지 않는다.
5. 코드의 역할이 명확하도록 구성한다.
6. 초보자가 이해할 수 있는 코드를 우선한다.
7. 동작하지 않는 기능을 구현된 것처럼 취급하지 않는다.
8. 매 단계마다 빌드와 실행을 확인한다.
 
---
 
# 2. 개발자의 C++ 학습 수준
 
현재 개발자는 C++ 초보자다.
 
따라서 개발 과정에서 다음 사항을 고려해야 한다.
 
## 2.1 설명이 필요한 C++ 개념
 
코드를 작성할 때 다음 개념이 등장하면 설명한다.
 
| 개념 | 설명 |
|---|---|
| 변수 | 데이터를 저장하는 공간 |
| 함수 | 특정 작업을 수행하는 코드 묶음 |
| 클래스 | 데이터와 기능을 하나로 묶는 설계도 |
| 객체 | 클래스를 바탕으로 생성한 실제 인스턴스 |
| 생성자 | 객체가 만들어질 때 실행되는 함수 |
| 소멸자 | 객체가 제거될 때 실행되는 함수 |
| 상속 | 기존 클래스를 확장하는 기능 |
| 다형성 | 같은 인터페이스로 서로 다른 동작을 수행하는 기능 |
| 포인터 | 메모리 주소를 저장하는 변수 |
| 참조 | 기존 객체를 다른 이름으로 사용하는 방식 |
| 헤더 파일 | 클래스와 함수의 선언을 담는 파일 |
| 소스 파일 | 실제 함수 구현을 담는 파일 |
| 네임스페이스 | 이름 충돌을 방지하기 위한 영역 |
| 템플릿 | 자료형에 독립적인 코드를 작성하는 기능 |
 
## 2.2 코드 작성 규칙
 
- C++20 표준을 사용한다.
- 가능하면 이해하기 쉬운 코드를 작성한다.
- 불필요하게 복잡한 템플릿과 메타 프로그래밍은 피한다.
- 메모리 관리는 RAII를 기본으로 한다.
- 소유권이 필요한 객체에는 `std::unique_ptr`를 우선 고려한다.
- 여러 객체가 공유해야 할 때만 `std::shared_ptr`를 고려한다.
- 원시 포인터를 무분별하게 사용하지 않는다.
- 클래스의 역할을 명확하게 분리한다.
- 헤더 파일에는 필요한 선언을 작성하고, 구현은 `.cpp`로 분리한다.
 
---
 
# 3. 개발 환경
 
## 3.1 필수 프로그램
 
| 프로그램 | 역할 |
|---|---|
| GCC / G++ | C++ 컴파일러 |
| CMake | 프로젝트 빌드 설정 |
| Ninja | 빠른 빌드 실행 도구 |
| Git | 소스 코드 버전 관리 |
| pkg-config | 라이브러리 컴파일 정보 확인 |
 
Fedora에서 설치:
 
```bash
sudo dnf install gcc-c++ cmake ninja-build git pkgconf-pkg-config
```
 
## 3.2 그래픽 개발 도구
 
```bash
sudo dnf install vulkan-headers vulkan-loader-devel glslc
```
 
Vulkan 관련 도구는 GPU 환경과 셰이더 개발을 확인하는 데 사용한다.
 
---
 
# 4. 사용하는 라이브러리
 
KDBEngine은 여러 라이브러리를 조합하여 개발한다.
 
라이브러리마다 담당하는 역할이 다르므로, 각 라이브러리가 무엇을 담당하는지 이해해야 한다.
 
## 4.1 wgpu-native
 
**역할: GPU 렌더링**
 
wgpu-native는 Rust의 wgpu 프로젝트에서 제공하는 네이티브 라이브러리다.
 
GPU를 이용하여 2D 및 3D 그래픽을 렌더링할 수 있다.
 
wgpu는 Vulkan, Metal, Direct3D 등의 그래픽 API를 추상화한다.
 
KDBEngine에서는 GPU와 통신하고 화면에 그래픽을 출력하는 역할을 담당한다.
 
중요한 점은 wgpu-native 자체가 게임 엔진은 아니라는 것이다.
 
다음 기능은 엔진에서 직접 구현해야 한다.
 
- 3D 객체 관리
- 씬 관리
- 카메라
- 게임 로직
- 리소스 관리
- 렌더링 구조
 
### wgpu-native의 주요 개념
 
| 개념 | 역할 |
|---|---|
| Instance | GPU 시스템과 연결하기 위한 시작점 |
| Adapter | 사용할 GPU 장치를 나타냄 |
| Device | GPU 작업을 수행하는 장치 객체 |
| Queue | GPU에 작업을 제출하는 대기열 |
| Buffer | GPU에 데이터를 저장하는 공간 |
| Texture | GPU 텍스처 데이터 |
| Shader | GPU에서 실행되는 셰이더 |
| Pipeline | 렌더링 작업의 설정 |
| Surface | 창에 렌더링 결과를 표시하는 대상 |
 
### 렌더링의 기본 흐름
 
```text
KDBEngine
    |
    v
wgpu Instance
    |
    v
GPU Adapter
    |
    v
Device / Queue
    |
    v
Buffer / Shader / Pipeline
    |
    v
Render Pass
    |
    v
Surface
    |
    v
화면 출력
```
 
### C++에서 사용하는 방법
 
wgpu-native는 C API를 제공한다.
 
일반적으로 `webgpu.h` 헤더를 사용한다.
 
```cpp
#include <webgpu/webgpu.h>
```
 
주의: wgpu-native의 API는 버전에 따라 달라질 수 있다. 실제 구현 시 설치된 버전의 헤더와 예제를 기준으로 코드를 작성해야 한다.
 
## 4.2 GLFW
 
**역할: 창 생성 및 사용자 입력**
 
GLFW는 운영체제에서 창을 생성하고 키보드와 마우스 입력을 처리하는 라이브러리다.
 
wgpu-native가 GPU 렌더링을 담당한다면 GLFW는 창과 입력을 담당한다.
 
### 주요 기능
 
- 게임 창 생성
- 창 크기 관리
- 키보드 입력
- 마우스 입력
- 마우스 커서 관리
- 창 닫기 이벤트
 
### 헤더 파일
 
```cpp
#include <GLFW/glfw3.h>
```
 
### 기본 창 생성 코드
 
```cpp
#include <GLFW/glfw3.h>
 
int main()
{
    if (!glfwInit())
    {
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
 
    while (!glfwWindowShouldClose(window))
    {
        glfwPollEvents();
    }
 
    glfwDestroyWindow(window);
    glfwTerminate();
 
    return 0;
}
```
 
### 코드 설명
 
- `glfwInit()` : GLFW를 초기화한다.
- `glfwWindowHint()` : 창 생성 옵션을 설정한다.
- `GLFW_NO_API` : GLFW가 OpenGL 컨텍스트를 생성하지 않도록 한다.
- `glfwCreateWindow()` : 게임 창을 생성한다.
- `glfwPollEvents()` : 키보드와 마우스 이벤트를 처리한다.
- `glfwWindowShouldClose()` : 창을 종료해야 하는지 확인한다.
- `glfwDestroyWindow()` : 창을 제거한다.
- `glfwTerminate()` : GLFW를 종료한다.
 
`GLFW_NO_API`를 사용하는 이유는 wgpu-native가 별도로 GPU 렌더링을 초기화하기 때문이다.
 
## 4.3 GLM
 
**역할: 3D 수학 연산**
 
GLM은 OpenGL Mathematics의 약자로, 그래픽 프로그래밍에서 사용하는 수학 라이브러리다.
 
OpenGL 전용으로만 사용할 수 있는 라이브러리는 아니며 Vulkan이나 wgpu 같은 그래픽 API와도 함께 사용할 수 있다.
 
### 주요 자료형
 
| 자료형 | 역할 |
|---|---|
| `glm::vec2` | 2차원 벡터 |
| `glm::vec3` | 3차원 벡터 |
| `glm::vec4` | 4차원 벡터 |
| `glm::mat3` | 3×3 행렬 |
| `glm::mat4` | 4×4 행렬 |
| `glm::quat` | 회전 표현을 위한 쿼터니언 |
 
### 사용 예시
 
```cpp
#include <glm/glm.hpp>
 
int main()
{
    glm::vec3 position(0.0f, 0.0f, 0.0f);
 
    position.x = 10.0f;
    position.y = 5.0f;
    position.z = 2.0f;
 
    return 0;
}
```
 
`glm::vec3`는 X, Y, Z 세 가지 값을 저장한다.
 
3D 객체의 위치, 회전, 크기 등을 표현할 때 사용한다.
 
### 행렬 사용 예시
 
```cpp
#include <glm/glm.hpp>
#include <glm/gtc/matrix_transform.hpp>
 
glm::mat4 model(1.0f);
 
model = glm::translate(
    model,
    glm::vec3(1.0f, 2.0f, 3.0f)
);
```
 
행렬은 3D 객체의 변환과 카메라 계산에 사용한다.
 
## 4.4 Dear ImGui
 
**역할: 개발자용 GUI**
 
Dear ImGui는 개발 도중 사용하는 디버그 UI와 편집 도구를 만들기 위한 라이브러리다.
 
예를 들어 다음 기능을 만들 수 있다.
 
- 객체 위치 조절
- 회전값 확인
- 크기 조절
- FPS 표시
- 렌더링 정보 표시
- 디버그 메뉴
 
게임 화면 자체를 만드는 데 반드시 필요한 라이브러리는 아니다.
 
## 4.5 fastgltf
 
**역할: 3D 모델 파일 로딩**
 
glTF 및 GLB 형식의 3D 모델을 읽기 위한 라이브러리다.
 
모델의 메시, 재질, 텍스처 등의 데이터를 가져오는 데 사용할 수 있다.
 
## 4.6 Jolt Physics
 
**역할: 물리 시뮬레이션**
 
Jolt Physics는 3D 물리 엔진 라이브러리다.
 
추후 다음 기능을 구현할 때 사용할 수 있다.
 
- 충돌 감지
- 강체 물리
- 중력
- 물리 기반 이동
 
초기 개발 단계에서는 추가하지 않고, 기본 렌더링이 완성된 후 도입한다.
 
---
 
# 5. 라이브러리 역할 정리
 
| 라이브러리 | 담당 기능 | 도입 시점 |
|---|---|---|
| wgpu-native | GPU 렌더링 | 초기 |
| GLFW | 창과 입력 | 초기 |
| GLM | 3D 수학 | 초기 |
| Dear ImGui | 개발자 UI | 중간 |
| fastgltf | 모델 로딩 | 중간 |
| Jolt Physics | 물리 시스템 | 후반 |
 
각 라이브러리의 기능을 중복해서 직접 구현하지 않는다.
 
다만 라이브러리가 제공하지 않는 엔진 기능은 KDBEngine 내부에서 구현한다.
 
---
 
# 6. C++ 프로젝트 구조
 
소스 코드가 많아지면 파일을 기능별로 분리해야 한다.
 
권장 프로젝트 구조:
 
```text
KDBEngine/
├── CMakeLists.txt
├── CMakePresets.json
│
├── include/
│   └── KDBEngine/
│       ├── Core/
│       │   ├── Engine.hpp
│       │   └── Application.hpp
│       │
│       ├── Graphics/
│       │   ├── Renderer.hpp
│       │   ├── Mesh.hpp
│       │   └── Material.hpp
│       │
│       ├── Scene/
│       │   ├── Scene.hpp
│       │   └── Object3D.hpp
│       │
│       ├── Input/
│       │   └── Input.hpp
│       │
│       └── Objects/
│           └── Cube.hpp
│
├── src/
│   ├── main.cpp
│   │
│   ├── Core/
│   │   ├── Engine.cpp
│   │   └── Application.cpp
│   │
│   ├── Graphics/
│   │   ├── Renderer.cpp
│   │   ├── Mesh.cpp
│   │   └── Material.cpp
│   │
│   ├── Scene/
│   │   ├── Scene.cpp
│   │   └── Object3D.cpp
│   │
│   ├── Input/
│   │   └── Input.cpp
│   │
│   └── Objects/
│       └── Cube.cpp
│
└── assets/
    ├── models/
    ├── textures/
    └── shaders/
```
 
## 6.1 폴더별 역할
 
| 폴더 | 역할 |
|---|---|
| Core | 엔진 초기화와 실행 관리 |
| Graphics | GPU 렌더링과 그래픽 리소스 |
| Scene | 씬과 객체 관리 |
| Input | 키보드와 마우스 입력 |
| Objects | 큐브 등 실제 3D 객체 |
| assets | 모델, 텍스처, 셰이더 파일 |
 
## 6.2 헤더와 소스 파일
 
C++에서는 선언과 구현을 분리하는 방식을 사용한다.
 
예를 들어 `Cube.hpp`에는 클래스의 구조를 작성한다.
 
```cpp
#pragma once
 
#include "KDBEngine/Scene/Object3D.hpp"
 
class Cube : public Object3D
{
public:
    Cube();
 
    void Update(float deltaTime) override;
};
```
 
`Cube.cpp`에는 실제 동작을 작성한다.
 
```cpp
#include "KDBEngine/Objects/Cube.hpp"
 
Cube::Cube()
{
}
 
void Cube::Update(float deltaTime)
{
    // 큐브의 동작을 처리한다.
}
```
 
`#pragma once`는 같은 헤더 파일이 중복으로 포함되는 것을 방지한다.
 
---
 
# 7. 객체지향 프로그래밍 설계
 
KDBEngine은 C++의 클래스와 상속을 활용한다.
 
## 7.1 Object3D 클래스
 
모든 3D 객체가 공통적으로 가져야 하는 정보를 관리한다.
 
```cpp
#pragma once
 
#include <glm/glm.hpp>
 
class Object3D
{
public:
    glm::vec3 position{0.0f};
    glm::vec3 rotation{0.0f};
    glm::vec3 scale{1.0f};
 
    virtual ~Object3D() = default;
 
    virtual void Update(float deltaTime)
    {
    }
};
```
 
각 변수의 역할:
 
- `position`: 객체의 위치
- `rotation`: 객체의 회전
- `scale`: 객체의 크기
- `Update()`: 객체의 동작을 갱신하는 함수
 
`virtual`은 자식 클래스가 부모 클래스의 함수를 재정의할 수 있도록 한다.
 
## 7.2 Cube 클래스
 
큐브는 Object3D를 상속받는다.
 
```cpp
#include "KDBEngine/Scene/Object3D.hpp"
 
class Cube : public Object3D
{
public:
    void Update(float deltaTime) override;
};
```
 
이렇게 하면 Cube는 Object3D의 위치, 회전, 크기를 사용할 수 있다.
 
## 7.3 Renderer와 Mesh의 분리
 
중요한 설계 원칙:
 
**Cube가 직접 GPU 렌더링 코드를 처리하지 않는다.**
 
역할을 나누면 다음과 같다.
 
| 클래스 | 담당 역할 |
|---|---|
| Object3D | 3D 객체의 공통 상태 |
| Cube | 큐브 객체의 특수한 동작 |
| Mesh | 정점과 인덱스 데이터 |
| Material | 재질과 셰이더 설정 |
| Renderer | GPU 렌더링 작업 |
| Scene | 객체 목록 관리 |
 
예를 들어 Cube 객체는 위치와 회전 정보를 가지고, Renderer는 그 정보를 이용해 GPU에 렌더링 작업을 제출한다.
 
이렇게 설계하면 나중에 Sphere, Plane, Model 같은 객체를 추가하기 쉽다.
 
---
 
# 8. CMake 기초
 
CMake는 C++ 프로젝트를 빌드하기 위한 설정 도구다.
 
CMake 자체가 C++ 컴파일러는 아니다.
 
CMake는 컴파일러와 빌드 도구가 어떻게 프로젝트를 빌드할지 설정한다.
 
## 8.1 기본적인 빌드 과정
 
```text
C++ 소스 코드
      |
      v
CMake 설정
      |
      v
Ninja 빌드 파일 생성
      |
      v
G++ 컴파일
      |
      v
실행 파일 생성
```
 
## 8.2 CMakeLists.txt
 
프로젝트의 빌드 설정을 작성하는 파일이다.
 
기본 예시:
 
```cmake
cmake_minimum_required(VERSION 3.25)
 
project(KDBEngine VERSION 0.1.0 LANGUAGES CXX)
 
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
 
find_package(glfw3 3.3 REQUIRED)
find_package(glm CONFIG REQUIRED)
 
add_executable(KDBEngine
    src/main.cpp
)
 
target_include_directories(KDBEngine PRIVATE
    ${PROJECT_SOURCE_DIR}/include
)
 
target_link_libraries(KDBEngine PRIVATE
    glfw
    glm::glm
)
```
 
### 주요 명령어 설명
 
| 명령어 | 역할 |
|---|---|
| `cmake_minimum_required` | 필요한 CMake 버전 지정 |
| `project` | 프로젝트 이름과 언어 설정 |
| `set` | 변수 설정 |
| `find_package` | 외부 라이브러리 찾기 |
| `add_executable` | 실행 파일 생성 |
| `target_include_directories` | 헤더 파일 검색 경로 지정 |
| `target_link_libraries` | 라이브러리 연결 |
 
위 예시는 GLFW와 GLM을 사용하는 초기 프로젝트 설정이다.
 
wgpu-native를 추가할 때는 실제 설치 경로와 라이브러리 패키징 방식에 맞춰 별도로 설정해야 한다.
 
## 8.3 CMakePresets.json
 
빌드 설정을 미리 저장하는 파일이다.
 
```json
{
  "version": 6,
  "configurePresets": [
    {
      "name": "linux-debug",
      "generator": "Ninja",
      "binaryDir": "${sourceDir}/build/debug",
      "cacheVariables": {
        "CMAKE_BUILD_TYPE": "Debug"
      }
    },
    {
      "name": "linux-release",
      "generator": "Ninja",
      "binaryDir": "${sourceDir}/build/release",
      "cacheVariables": {
        "CMAKE_BUILD_TYPE": "Release"
      }
    }
  ],
  "buildPresets": [
    {
      "name": "linux-debug",
      "configurePreset": "linux-debug"
    },
    {
      "name": "linux-release",
      "configurePreset": "linux-release"
    }
  ]
}
```
 
Debug는 개발과 디버깅에 사용한다.
 
Release는 최종 실행 성능을 고려한 빌드에 사용한다.
 
---
 
# 9. 기본 터미널 명령어
 
## 9.1 디렉터리 이동
 
```bash
cd KDBEngine
```
 
현재 디렉터리 확인:
 
```bash
pwd
```
 
파일 목록 확인:
 
```bash
ls -la
```
 
## 9.2 파일 생성
 
```bash
mkdir -p include/KDBEngine/Core
mkdir -p src/Core
touch src/Core/Engine.cpp
touch include/KDBEngine/Core/Engine.hpp
```
 
## 9.3 CMake 빌드
 
프로젝트 루트에서 실행한다.
 
Debug 설정:
 
```bash
cmake --preset linux-debug
```
 
빌드:
 
```bash
cmake --build --preset linux-debug
```
 
실행:
 
```bash
./build/debug/KDBEngine
```
 
Release 빌드:
 
```bash
cmake --preset linux-release
cmake --build --preset linux-release
```
 
## 9.4 빌드 오류 확인
 
빌드 프리셋 확인:
 
```bash
cmake --list-presets=build
```
 
빌드 파일 직접 사용:
 
```bash
cmake --build build/debug
```
 
빌드 디렉터리를 초기화해야 할 때:
 
```bash
rm -rf build/debug
cmake --preset linux-debug
cmake --build --preset linux-debug
```
 
주의: `build/debug`를 삭제하면 해당 디렉터리의 빌드 결과와 캐시가 제거된다. 소스 코드는 삭제되지 않는다.
 
---
 
# 10. 엔진 실행 구조
 
KDBEngine은 Engine 클래스를 중심으로 실행한다.
 
전체적인 구조:
 
```text
main.cpp
   |
   v
Engine
   |
   +-- Initialize()
   |
   +-- Run()
   |     |
   |     +-- Input
   |     |
   |     +-- Scene Update
   |     |
   |     +-- Renderer
   |
   +-- Shutdown()
```
 
## 10.1 main.cpp의 역할
 
main.cpp는 엔진을 시작하는 역할만 담당한다.
 
```cpp
#include "KDBEngine/Core/Engine.hpp"
 
int main()
{
    Engine engine;
 
    if (!engine.Initialize())
    {
        return -1;
    }
 
    engine.Run();
    engine.Shutdown();
 
    return 0;
}
```
 
## 10.2 Engine 클래스의 역할
 
Engine은 전체 시스템의 초기화와 실행을 관리한다.
 
- 창 생성
- GPU 초기화
- 입력 시스템 초기화
- 씬 관리
- 프레임 루프
- 시스템 종료
 
엔진의 모든 기능을 Engine 클래스 하나에 넣지 않는다.
 
각 기능은 별도의 클래스로 분리한다.
 
---
 
# 11. 개발 단계
 
기능을 순서대로 구현한다.
 
## 1단계: 프로젝트 기본 구조
 
- [ ] CMake 프로젝트 생성
- [ ] GLFW 연결
- [ ] GLM 연결
- [ ] 창 생성
- [ ] 창 종료 처리
 
완료 기준: KDBEngine 창이 정상적으로 열리고 닫힌다.
 
## 2단계: GPU 초기화
 
- [ ] wgpu-native 연결
- [ ] GPU Adapter 확인
- [ ] Device 생성
- [ ] Queue 생성
- [ ] GLFW 창과 GPU Surface 연결
- [ ] 화면 출력 확인
 
완료 기준: GPU를 초기화하고 창에 렌더링 결과를 출력할 수 있다.
 
## 3단계: 기본 렌더링
 
- [ ] 셰이더 작성
- [ ] 정점 버퍼 생성
- [ ] 렌더링 파이프라인 생성
- [ ] 삼각형 렌더링
- [ ] 큐브 렌더링
 
완료 기준: 3D 큐브가 화면에 표시된다.
 
## 4단계: 객체 시스템
 
- [ ] Object3D 클래스
- [ ] Cube 클래스
- [ ] Mesh 클래스
- [ ] Renderer 클래스
- [ ] Scene 클래스
 
완료 기준: Scene에 객체를 추가하고 렌더링할 수 있다.
 
## 5단계: 카메라 및 입력
 
- [ ] 카메라 위치
- [ ] 카메라 회전
- [ ] 투영 행렬
- [ ] 키보드 입력
- [ ] 마우스 입력
- [ ] 카메라 이동
 
완료 기준: 사용자가 카메라를 조작할 수 있다.
 
## 6단계: 추가 기능
 
- [ ] 텍스처
- [ ] 재질
- [ ] 조명
- [ ] 모델 로딩
- [ ] 디버그 UI
- [ ] 물리 시스템
 
기본 기능이 안정화된 뒤 하나씩 추가한다.
 
---
 
# 12. AI 코딩 도구 및 개발 협업 규칙
 
AI 코딩 도구를 사용하더라도 개발자가 코드의 동작을 이해할 수 있어야 한다.
 
## 12.1 코드 작성 규칙
 
AI는 다음 규칙을 준수해야 한다.
 
1. 개발자가 C++ 초보자라는 점을 고려한다.
2. 요청받은 기능을 작은 단계로 나누어 구현한다.
3. 코드 작성 전에 해당 기능의 목적과 구조를 설명한다.
4. 새로운 C++ 문법이 나오면 간단한 설명을 제공한다.
5. 헤더와 소스 파일을 적절히 분리한다.
6. 기존 프로젝트 구조를 임의로 변경하지 않는다.
7. 기존 코드를 삭제하거나 대규모로 수정하기 전에 이유를 설명한다.
8. 사용하지 않는 라이브러리를 추가하지 않는다.
9. 실제로 존재하지 않는 API를 만들어서 사용하지 않는다.
10. 설치된 라이브러리 버전과 API를 확인한다.
11. 코드를 작성한 뒤 CMake 빌드 가능 여부를 확인한다.
12. 빌드하지 않았다면 빌드 성공이라고 주장하지 않는다.
 
## 12.2 설명 규칙
 
코드를 작성할 때 다음 내용을 포함한다.
 
- 이 코드가 무엇을 하는가?
- 왜 필요한가?
- 어느 파일에 작성해야 하는가?
- 다른 클래스와 어떻게 연결되는가?
- 사용된 C++ 문법은 무엇인가?
- 외부 라이브러리는 어떤 역할을 하는가?
 
## 12.3 개발 우선순위
 
다음 순서를 지킨다.
 
1. 이해하기 쉬운 코드
2. 올바른 동작
3. 유지보수하기 쉬운 구조
4. 성능 최적화
 
초기부터 불필요하게 복잡한 엔진 아키텍처를 만들지 않는다.
 
---
 
# 13. 최종 개발 방향
 
KDBEngine은 외부 라이브러리를 단순히 연결하는 프로젝트가 아니다.
 
외부 라이브러리는 GPU 렌더링, 창 생성, 수학 계산 등의 기반 기능을 제공한다.
 
엔진의 핵심 구조는 직접 구현한다.
 
```text
                 KDBEngine
                     |
       +-------------+-------------+
       |             |             |
      Core         Graphics       Scene
       |             |             |
     Engine       Renderer      Object3D
       |             |             |
   Application      Mesh          Cube
       |             |             |
       +-------------+-------------+
                     |
              External Libraries
                     |
        +------------+------------+
        |            |            |
    wgpu-native     GLFW         GLM
        |
      GPU
```
 
최종적으로 목표하는 것은 개발자가 직접 3D 객체를 생성하고, 위치와 회전을 조절하고, 카메라를 움직이며, 씬을 구성할 수 있는 독립적인 C++ 3D 엔진이다.
 
**가장 중요한 원칙은 기능을 하나씩 구현하고, 구현한 코드의 동작 원리를 개발자가 이해하는 것이다.**
 
---
 
# 14. 참고 문서
 
## C++와 빌드
 
- [LearnCpp](https://www.learncpp.com/): C++ 기초부터
- [cppreference (한국어)](https://ko.cppreference.com/): 표준 라이브러리 찾아보기
- [CMake 튜토리얼](https://cmake.org/cmake/help/latest/guide/tutorial/index.html)
- [Git 서브모듈](https://git-scm.com/book/ko/v2/Git-%EB%8F%84%EA%B5%AC-%EC%84%9C%EB%B8%8C%EB%AA%A8%EB%93%88)
 
## 지금 필요한 라이브러리
 
- [GLFW 문서](https://www.glfw.org/docs/latest/): 창과 입력
- [GLFW 입력 안내](https://www.glfw.org/docs/latest/input_guide.html)
- [GLM 매뉴얼](https://github.com/g-truc/glm/blob/master/manual.md): 3D 수학
- [wgpu-native](https://github.com/gfx-rs/wgpu-native): GPU 렌더링
- [webgpu.h 문서](https://webgpu-native.github.io/webgpu-headers/): C API 설명
- [Learn WebGPU for C++](https://eliemichel.github.io/LearnWebGPU/): 단계별 강좌
 
> 강좌의 코드는 사용하는 wgpu 버전이 다를 수 있습니다.
> 오류가 나면 `external/wgpu/include/webgpu/webgpu.h`를 기준으로 확인합니다.
 
## 나중에 필요한 라이브러리
 
- [Dear ImGui](https://github.com/ocornut/imgui/wiki): 디버그 UI
- [fastgltf](https://fastgltf.readthedocs.io/): 3D 모델 불러오기
- [Jolt Physics](https://jrouwe.github.io/JoltPhysics/): 물리
 
