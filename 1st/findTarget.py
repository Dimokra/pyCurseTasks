def findTarget(targetValue, line):
    count = 0
    for symbol in line:
        if symbol in targetValue:
            count += 1
    return count

# targetValue = input()
# line = input()
targetValue = "aA"
line = "aAAbb"
print(findTarget(targetValue, line))