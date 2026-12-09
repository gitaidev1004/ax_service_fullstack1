import csv

FILE = "02_market/competitors.csv"


def load(path):
    """CSV 파일을 읽어 행 목록으로 돌려준다."""
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.reader(f))


def show(rows):
    """각 열의 최대 너비에 맞춰 표를 출력한다."""
    widths = []
    for col in range(len(rows[0])):
        widths.append(max(len(row[col]) for row in rows))
    for index, row in enumerate(rows):
        line = "  ".join(value.ljust(widths[i]) for i, value in enumerate(row))
        print(line)
        if index == 0:
            print("-" * len(line))


if __name__ == "__main__":
    show(load(FILE))
