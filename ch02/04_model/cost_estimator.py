# LLM 호출 비용을 추정한다

PRICE_PER_1K_INPUT = 0.6     # 입력 1,000 토큰당 원화(가정)
PRICE_PER_1K_OUTPUT = 2.4    # 출력 1,000 토큰당 원화(가정)


def monthly_cost(users, calls_per_day, input_tokens, output_tokens):
    """월 예상 비용(원)을 계산해 돌려준다."""
    days = 30
    total_calls = users * calls_per_day * days
    input_cost = total_calls * input_tokens / 1000 * PRICE_PER_1K_INPUT
    output_cost = total_calls * output_tokens / 1000 * PRICE_PER_1K_OUTPUT
    return total_calls, input_cost + output_cost


def report(users, price):
    """구독료 대비 원가율을 출력한다."""
    calls, cost = monthly_cost(users, 3, 1200, 400)
    revenue = users * price
    rate = cost / revenue * 100
    print(f"사용자 {users:>5}명  호출 {calls:>8,}회")
    print(f"  월 비용 {cost:>12,.0f}원")
    print(f"  월 매출 {revenue:>12,.0f}원")
    print(f"  원가율 {rate:>12.1f}%")


if __name__ == "__main__":
    for count in (100, 1000, 10000):
        report(count, 9900)
        print("-" * 34)
