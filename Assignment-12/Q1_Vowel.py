def ChkVowel(Char):
    if Char in ('a', 'e', 'i', 'o', 'u'):
        return True
    else:
        return False


def main():
    Value = input("Enter character: ")

    Ans = ChkVowel(Value.lower())

    if Ans == True:
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()