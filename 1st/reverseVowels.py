def reverseVowels(line):
    vowels = "aeiouAEIOU"
    found_vowels = [letter for letter in line if letter in vowels]
    result = []
    for letter in line:
        if letter in vowels:
            last_vowel = found_vowels.pop()
            result.append(last_vowel)
        else:
            result.append(letter)
    return "".join(result)


if __name__ == "__main__":
    # text = input("Введите строку: ")
    text = "Hello world"
    print(reverseVowels(text))