def shift(s, nums):
  result = []
  total_shift = 0

  for i in range(len(s) - 1, -1, -1):
    total_shift = (total_shift + nums[i]) % 26
    position = ord(s[i]) - ord("a")
    new_position = (position + total_shift) % 26
    result.append(chr(new_position + ord("a")))
  result.reverse()
  return "".join(result)

print(shift("abc", [3, 5, 9]))  
print(shift("aaa", [1, 2, 3]))  
