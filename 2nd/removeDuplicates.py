import ast

def removeDuplicates(nums) -> tuple:
    nums = list(nums)
    if not nums:
        return 0, nums
    k = 1 
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1
    for i in range(k, len(nums)):
        nums[i] = None
    return k, nums


nums = ast.literal_eval(input())
count, result = removeDuplicates(nums)
print(count)
print(result)