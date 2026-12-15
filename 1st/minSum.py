def minSum(number):
    digits = sorted(str(number))
    first_number = int("".join(digits[0::2]))
    second_number = int("".join(digits[1::2]))
    return first_number + second_number

if __name__ == "__main__":
    # number = int(input())
    number = 2932
    print(minSum(number))