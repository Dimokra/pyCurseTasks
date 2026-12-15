rows = int(input())
cols = int(input())
numbers = input().split()

matrix = []
index = 0
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(numbers[index]))
        index += 1
    matrix.append(row)

for row in matrix:
    print(" ".join(str(number) for number in row))