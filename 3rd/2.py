def get_diagonal(matrix, diag=True):
  size = len(matrix)
  result = []

  for i in range(size):
    if diag:
      result.append(matrix[i][i])
    else:
      result.append(matrix[size - 1 - i][i])
  return result

print(get_diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(get_diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]], diag=False))