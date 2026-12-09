def make_greeting(name):
    """이름을 받아 인사말을 돌려준다."""
    if name == "":
        return "이름을 입력해 주세요"
    return name + "님, 안녕하세요!"


if __name__ == "__main__":
    print(make_greeting("홍길동"))
    print(make_greeting(""))
