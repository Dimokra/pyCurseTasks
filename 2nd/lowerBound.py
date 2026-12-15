import ast

def lowerBound(nums: list, value: int) -> int:
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < value:
            left = mid + 1
        else:
            right = mid
    return left


def searchRange(nums: list, target: int) -> list:
    first = lowerBound(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lowerBound(nums, target + 1) - 1
    return [first, last]


nums = ast.literal_eval(input())
target = int(input())
print(searchRange(nums, target))