def transpose(matrix):
  size = len(matrix)
  result = []
  for j in range(size):
    new_row = []
    for i in range(size):
      new_row.append(matrix[i][j])
    result.append(new_row)
  return result

print(transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))