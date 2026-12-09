# 프로젝트 폴더 구조를 만든다
import os

BASE = "project"

FOLDERS = [
    "docs",
    "docs/research",
    "design",
    "data",
]

FILES = {
    "README.md": "# 프로젝트명\n\n## 한 줄 소개\n\n## 팀 구성\n\n## 산출물 목록\n",
    "docs/01_problem_statement.md": "# 문제 정의서\n\n## 1. 문제 진술\n\n## 2. 근거\n",
    "docs/02_persona.md": "# 페르소나\n\n## 기본 정보\n\n## 목표\n\n## 불편\n",
    "docs/04_requirements.md": "# 요구사항 명세서\n\n## 1. 기능 요구사항\n\n## 2. 비기능 요구사항\n",
}


def make_folders(base, folders):
    """폴더를 만든다. 이미 있으면 넘어간다."""
    for name in folders:
        path = os.path.join(base, name)
        os.makedirs(path, exist_ok=True)
        print("폴더 준비:", path)


def make_files(base, files):
    """기본 파일을 만든다. 이미 있으면 덮어쓰지 않는다."""
    for name, content in files.items():
        path = os.path.join(base, name)
        if os.path.exists(path):
            print("이미 있음:", path)
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("파일 생성:", path)


if __name__ == "__main__":
    make_folders(BASE, FOLDERS)
    make_files(BASE, FILES)
    print("프로젝트 폴더 준비 완료")
