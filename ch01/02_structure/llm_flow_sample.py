# LLM API 호출의 흐름만 흉내 낸 예제 (실제 통신은 하지 않는다)

def fake_llm(messages):
    """요청을 받아 답변 형식의 딕셔너리를 돌려주는 가짜 모델"""
    user_text = messages[-1]["content"]
    answer = "질문을 확인했습니다: " + user_text
    return {"role": "assistant", "content": answer}


def ask(question, system_rule):
    messages = [
        {"role": "system", "content": system_rule},
        {"role": "user", "content": question},
    ]
    print("[요청] 보낸 메시지 수:", len(messages))
    result = fake_llm(messages)
    print("[응답]", result["content"])
    return result


if __name__ == "__main__":
    ask("이번 달 지출이 왜 늘었나요?", "너는 친절한 가계부 도우미다.")
