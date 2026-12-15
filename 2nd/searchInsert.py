import ast

def searchInsert(listNum: list, targetValue: int) -> int:
    left, right = 0, len(listNum)
    while left < right:
        mid = (left + right) // 2
        if listNum[mid] < targetValue:
            left = mid + 1
        else:
            right = mid
    return left


listNum = ast.literal_eval(input())
targetValue = int(input())
print(searchInsert(listNum, targetValue))