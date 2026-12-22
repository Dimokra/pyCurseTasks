UTF8_FILE = "utf8_bytes.txt"


def validUtf8(data: list) -> bool:
    need = 0
    for x in data:
        x &= 0xFF
        if need == 0:
            if x >> 7 == 0b0:
                continue
            elif x >> 5 == 0b110:
                need = 1
            elif x >> 4 == 0b1110:
                need = 2
            elif x >> 3 == 0b11110:
                need = 3
            else:
                return False
        else:
            if x >> 6 != 0b10:
                return False
            need -= 1
    return need == 0


with open(UTF8_FILE, encoding="utf-8") as f:
    for line in f:
        if line.strip():
            print(validUtf8(list(map(int, line.split()))))