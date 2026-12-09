# 요구사항 목록의 빠진 항목과 중복을 점검한다

REQUIRED_KEYS = ("desc", "input", "output", "accept", "basis")

requirements = [
    {"id": "FR-01", "desc": "자료 자동 수집", "input": "출처 목록",
     "output": "수집 자료", "accept": "3회 재시도", "basis": "UR-02"},
    {"id": "FR-02", "desc": "AI 요약 생성", "input": "품목 ID",
     "output": "요약문", "accept": "10초 이내", "basis": "UR-01"},
    {"id": "FR-03", "desc": "근거 표시", "input": "요약 ID",
     "output": "자료 목록", "accept": "", "basis": "UR-04"},
    {"id": "FR-03", "desc": "알림 발송", "input": "품목 ID",
     "output": "알림", "accept": "5% 변동 시", "basis": ""},
]


def find_duplicates(items):
    """중복된 ID를 찾아 목록으로 돌려준다."""
    seen = set()
    duplicated = []
    for item in items:
        if item["id"] in seen:
            duplicated.append(item["id"])
        seen.add(item["id"])
    return duplicated


def find_missing(items):
    """필수 항목이 비어 있는 요구사항을 찾는다."""
    result = []
    for item in items:
        empty = [key for key in REQUIRED_KEYS if not item.get(key)]
        if empty:
            result.append((item["id"], empty))
    return result


if __name__ == "__main__":
    print(f"요구사항 {len(requirements)}건 점검")
    print("-" * 36)
    for rid in find_duplicates(requirements):
        print(f"[중복] ID가 두 번 쓰였습니다: {rid}")
    for rid, keys in find_missing(requirements):
        print(f"[누락] {rid} -> {', '.join(keys)}")
    print("점검 완료")
