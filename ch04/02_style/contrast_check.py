# 두 색상의 명도 대비를 계산해 접근성 기준 통과 여부를 알려 준다


def hex_to_rgb(code):
    """#1F6FEB 형태의 색상 코드를 0~255 세 값으로 바꾼다."""
    code = code.lstrip("#")
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    """사람 눈이 느끼는 밝기(상대 휘도)를 계산한다."""
    channels = []
    for value in rgb:
        v = value / 255
        if v <= 0.03928:
            channels.append(v / 12.92)
        else:
            channels.append(((v + 0.055) / 1.055) ** 2.4)
    r, g, bl = channels
    return 0.2126 * r + 0.7152 * g + 0.0722 * bl


def contrast(fore, back):
    """두 색의 명도 대비(1~21)를 돌려준다."""
    l1 = luminance(hex_to_rgb(fore))
    l2 = luminance(hex_to_rgb(back))
    bright, dark = max(l1, l2), min(l1, l2)
    return (bright + 0.05) / (dark + 0.05)


PAIRS = [
    ("본문 글자", "#1B2230", "#FFFFFF"),
    ("보조 글자", "#5A6477", "#FFFFFF"),
    ("버튼 글자", "#FFFFFF", "#1F6FEB"),
    ("흐린 안내", "#B9C0CC", "#FFFFFF"),
]

if __name__ == "__main__":
    for name, fore, back in PAIRS:
        value = contrast(fore, back)
        mark = "통과" if value >= 4.5 else "미달"
        print(f"{name:<10} {fore} / {back}  대비 {value:5.2f}  {mark}")
