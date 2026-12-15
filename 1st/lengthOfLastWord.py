def lengthOfLastWord(line):
    words = line.split()
    if len(words) == 0:
        return 0
    last_word = words[-1]
    return len(last_word)

if __name__ == "__main__":
    # line = input()
    line = "Hello from the bottom"
    print(lengthOfLastWord(line))