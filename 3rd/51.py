def find_target(matrix, target):
  count = 0
  positions = []
  for i in range(len(matrix)):
    for k in range(len(matrix[i])):
      if matrix[i][k] == target:
        count += 1
        positions.append([i,k])
  return count, positions

count, positions = find_target([[5, 7], [3, 7]], 7)
print(count, positions)

count, positions = find_target([[5, 7], [3, 7]], 10)
print(count, positions)