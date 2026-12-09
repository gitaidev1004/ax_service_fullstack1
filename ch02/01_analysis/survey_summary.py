# 설문 응답을 집계해 항목별 비율을 출력한다

responses = [
    "자료가 흩어져 있다",
    "읽을 시간이 없다",
    "자료가 흩어져 있다",
    "근거를 믿기 어렵다",
    "읽을 시간이 없다",
    "자료가 흩어져 있다",
    "읽을 시간이 없다",
    "자료가 흩어져 있다",
]


def summarize(items):
    """항목별 개수를 세어 딕셔너리로 돌려준다."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def print_report(counts, total):
    """개수와 비율을 보기 좋게 출력한다."""
    ordered = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
    for name, count in ordered:
        rate = count / total * 100
        bar = "#" * count
        print(f"{name:<14} {count:>2}건 {rate:5.1f}%  {bar}")


if __name__ == "__main__":
    total = len(responses)
    print(f"총 응답 수: {total}건")
    print("-" * 44)
    print_report(summarize(responses), total)
