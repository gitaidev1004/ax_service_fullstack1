# 프로젝트 산출물이 준비되었는지 점검한다
import os

BASE = "project"

REQUIRED = [
    ("docs/01_problem_statement.md", "문제 정의서"),
    ("docs/02_persona.md", "페르소나"),
    ("docs/03_scenario.md", "사용자 시나리오"),
    ("docs/04_requirements.md", "요구사항 명세서"),
    ("docs/05_priority.md", "우선순위 결정"),
    ("docs/06_screen_list.md", "화면 목록"),
    ("docs/07_architecture.md", "시스템 구성도"),
    ("README.md", "프로젝트 소개"),
]

MIN_BYTES = 200


def inspect(base, items):
    """파일의 존재 여부와 최소 분량을 확인한다."""
    rows = []
    for path, label in items:
        full = os.path.join(base, path)
        if not os.path.exists(full):
            rows.append((label, path, "없음"))
        elif os.path.getsize(full) < MIN_BYTES:
            rows.append((label, path, "내용 부족"))
        else:
            rows.append((label, path, "완료"))
    return rows


if __name__ == "__main__":
    rows = inspect(BASE, REQUIRED)
    done = sum(1 for _, _, state in rows if state == "완료")

    print("산출물 점검")
    print("-" * 52)
    for label, path, state in rows:
        mark = "O" if state == "완료" else "X"
        print(f"[{mark}] {label:<14} {state:<8} {path}")
    print("-" * 52)
    print(f"{done} / {len(rows)} 완료")
