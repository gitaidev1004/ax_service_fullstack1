# 생성된 HTML에 필수 항목이 들어 있는지 점검한다

TARGET = "04_prototype/dashboard.html"

CHECKS = [
    ('lang="ko"', "문서 언어 지정"),
    ('charset="utf-8"', "한글 인코딩 지정"),
    ("viewport", "모바일 화면 설정"),
    ("<title>", "문서 제목"),
    ("<header", "머리말 영역"),
    ("<main", "본문 영역"),
    ("<footer", "꼬리말 영역"),
]


def read_text(path):
    """파일 내용을 문자열로 읽어 돌려준다."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def check(html):
    """필수 항목의 포함 여부를 (항목, 설명, 결과)로 돌려준다."""
    result = []
    for token, label in CHECKS:
        result.append((token, label, token in html))
    return result


if __name__ == "__main__":
    html = read_text(TARGET)
    rows = check(html)
    passed = sum(1 for _, _, ok in rows if ok)

    print(f"{TARGET} 점검 결과")
    print("-" * 40)
    for token, label, ok in rows:
        mark = "O" if ok else "X"
        print(f"[{mark}] {label:<16} {token}")
    print("-" * 40)
    print(f"{passed} / {len(rows)} 항목 통과")
