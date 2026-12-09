# 요구사항과 화면의 연결을 점검한다

requirements = ["FR-00", "FR-01", "FR-02", "FR-03", "FR-04", "NFR-05"]

screens = {
    "SC-01": ["FR-00"],
    "SC-02": ["FR-02"],
    "SC-03": ["FR-02", "FR-03"],
    "SC-04": ["FR-04"],
    "SC-05": ["FR-01"],
}


def covered(screen_map):
    """화면에 연결된 요구사항 집합을 돌려준다."""
    result = set()
    for items in screen_map.values():
        result.update(items)
    return result


if __name__ == "__main__":
    linked = covered(screens)
    missing = [r for r in requirements if r not in linked]
    empty = [name for name, items in screens.items() if not items]

    print(f"요구사항 {len(requirements)}건 / 화면 {len(screens)}개")
    print("-" * 36)
    if missing:
        print("[화면 없음] " + ", ".join(missing))
    if empty:
        print("[요구사항 없음] " + ", ".join(empty))
    if not missing and not empty:
        print("모든 요구사항이 화면과 연결되었습니다.")
