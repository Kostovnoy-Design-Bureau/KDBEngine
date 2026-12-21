#!/usr/bin/env python3
"""KDBEngine 관리 도구. 실행: python3 tools/manage.py"""
import json
import shutil
import subprocess
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTERNAL = ROOT / "external"
CONFIG = ROOT / "tools" / "config.json"

# 이름: (GitHub 저장소, 버전 태그)
LIBS = {
    "glfw": ("glfw/glfw", "3.4"),
    "glm": ("g-truc/glm", "1.0.2"),
    "imgui": ("ocornut/imgui", "v1.93.1"),
    "fastgltf": ("spnda/fastgltf", "v1.0.3"),
    "JoltPhysics": ("jrouwe/JoltPhysics", "v5.5.0"),
}
WGPU_VERSION = "v29.0.1.1"
WGPU_URL = ("https://github.com/gfx-rs/wgpu-native/releases/download/"
            f"{WGPU_VERSION}/wgpu-linux-x86_64-release.zip")
OPTIONAL = ["IMGUI", "FASTGLTF", "JOLT"]
APT_PACKAGES = ["g++", "cmake", "ninja-build", "git", "pkg-config",
                "xorg-dev", "libwayland-dev", "libxkbcommon-dev"]


def load_config():
    config = {"preset": "linux-debug", "jobs": 2, **{n: False for n in OPTIONAL}}
    if CONFIG.exists():
        config.update(json.loads(CONFIG.read_text()))
    return config


def save_config(config):
    CONFIG.write_text(json.dumps(config, indent=2) + "\n")


def run(*cmd):
    """명령을 보여주고 실행. 실패하면 CalledProcessError."""
    print(">", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def install_packages(config):
    run("sudo", "apt", "update")
    run("sudo", "apt", "install", "-y", *APT_PACKAGES)


def get_libs(config):
    modules = ROOT / ".gitmodules"
    for name, (repo, tag) in LIBS.items():
        path = f"external/{name}"
        if modules.exists() and f"path = {path}\n" in modules.read_text():
            run("git", "submodule", "update", "--init", "--depth", "1", path)
        else:
            run("git", "submodule", "add", "--depth", "1",
                f"https://github.com/{repo}", path)
        run("git", "-C", path, "fetch", "--depth", "1", "origin", "tag", tag)
        run("git", "-C", path, "checkout", "--quiet", tag)
        run("git", "add", path)  # 사용할 버전을 저장소에 기록

    target = EXTERNAL / "wgpu"
    stamp = target / "version.txt"
    if stamp.exists() and stamp.read_text() == WGPU_VERSION:
        print("wgpu-native는 이미 있습니다.")
        return
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    archive = target / "wgpu.zip"
    print("wgpu-native 다운로드 중...")
    urllib.request.urlretrieve(WGPU_URL, archive)
    with zipfile.ZipFile(archive) as z:
        z.extractall(target)
    archive.unlink()
    stamp.write_text(WGPU_VERSION)


def build(config):
    flags = [f"-DKDB_USE_{n}={'ON' if config[n] else 'OFF'}" for n in OPTIONAL]
    run("cmake", "--preset", config["preset"], *flags)
    run("cmake", "--build", "--preset", config["preset"],
        "-j", str(config["jobs"]))


def run_engine(config):
    folder = config["preset"].removeprefix("linux-")
    run(str(ROOT / "build" / folder / "KDBEngine"))


def clean(config):
    if input("build 폴더를 삭제할까요? (y/n): ").lower() == "y":
        shutil.rmtree(ROOT / "build", ignore_errors=True)


def toggle_preset(config):
    config["preset"] = ("linux-release" if config["preset"] == "linux-debug"
                        else "linux-debug")
    save_config(config)


def toggle_optional(config):
    name = input(f"켜고 끌 라이브러리 {OPTIONAL}: ").strip().upper()
    if name in OPTIONAL:
        config[name] = not config[name]
        save_config(config)
    else:
        print("없는 이름입니다.")


def quick_setup(config):
    for step in (install_packages, get_libs, build):
        step(config)


MENU = {
    "0": ("처음 설정 (설치 → 받기 → 빌드)", quick_setup),
    "1": ("시스템 패키지 설치", install_packages),
    "2": ("라이브러리 받기", get_libs),
    "3": ("빌드", build),
    "4": ("실행", run_engine),
    "5": ("Debug / Release 전환", toggle_preset),
    "6": ("선택 라이브러리 켜기/끄기", toggle_optional),
    "7": ("빌드 폴더 정리", clean),
}


def main():
    while True:
        config = load_config()
        used = [n for n in OPTIONAL if config[n]]
        print("\n" + "=" * 50)
        print(f"KDBEngine | {config['preset']} | 선택: {used or '없음'}")
        print("=" * 50)
        for key, (title, _) in MENU.items():
            print(f"  [{key}] {title}")
        print("  [q] 종료")
        try:
            choice = input("선택: ").strip().lower()
            if choice == "q":
                break
            if choice in MENU:
                MENU[choice][1](config)
        except subprocess.CalledProcessError as error:
            print(f"실패했습니다 (종료 코드 {error.returncode}). 위 오류를 확인하세요.")
        except (KeyboardInterrupt, EOFError):
            print()
            break


if __name__ == "__main__":
    main()
