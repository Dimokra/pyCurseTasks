MONTHS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]

WEATHER_FILE = "data_weather.txt"


def countRisingDays(path: str) -> list:
    rises = [0] * 12
    prev = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            date, temp = parts[1], int(parts[2])
            month = int(date.split("-")[1])
            if prev is not None and temp > prev:
                rises[month - 1] += 1
            prev = temp
    return rises


for name, cnt in zip(MONTHS, countRisingDays(WEATHER_FILE)):
    print(f"{name}: {cnt}")