import statistics

DATA_FILE = "data.txt"


def readRows(path: str) -> dict:
    rows = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            recId, rest = line.split(maxsplit=1)
            rows[int(recId)] = [int(x) for x in rest.split(",") if x.strip()]
    return rows


rows = readRows(DATA_FILE)
print(f"Количество строк в файле: {len(rows)}")

num = int(input("Введите номер строки: "))
if num in rows:
    print(f"медианное значение в этой строке: {float(statistics.median(rows[num]))}")
else:
    print("Такой строки нет в файле")