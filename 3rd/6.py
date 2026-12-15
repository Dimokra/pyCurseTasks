def largest_square(matrix):
  rows = len(matrix)
  cols = len(matrix[0])
  dp = [[0] * cols for _ in range(rows)]
  best_side = 0
  best_row = 0
  best_col = 0
  for i in range(rows):
    for j in range(cols):
      if matrix[i][j] == "1":
        if i == 0 or j == 0:
          dp[i][j] = 1
        else:
          dp[i][j] = min(dp[i - 1][j], dp[i][i - 1], dp[i - 1][i - 1]) + 1
        if dp[i][j] > best_side:
          best_side = dp[i][j]
          best_row = i
          best_col = j
  return best_side, best_row, best_col

matrix = [
    ["1", "0", "1", "0", "0"],
    ["1", "0", "1", "1", "1"],
    ["1", "1", "1", "1", "1"],
    ["1", "0", "0", "1", "0"],
]

side, row, col = largest_square(matrix)

print(side * side)

for i in range(row - side + 1, row + 1):
    line = []
    for j in range(col - side + 1, col + 1):
        line.append(matrix[i][j])
    print(" ".join(line))