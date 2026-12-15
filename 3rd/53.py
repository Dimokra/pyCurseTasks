def is_symmetric(n, matrix):
  for i in range(n):
    for j in range(n):
      if matrix[i][j] != matrix[j][i]:
        return False
  return True

print(is_symmetric(3, [[0, 1, 2], [1, 5, 3], [2, 3, 4]]))
print(is_symmetric(3, [[0, 0, 0], [0, 0, 0], [1, 0, 0]]))