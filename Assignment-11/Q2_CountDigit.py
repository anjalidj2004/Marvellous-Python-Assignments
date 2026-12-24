def CountDigit(No):
    Count = 0

    while No > 0:
        Count = Count + 1
        No = No // 10

    return Count


def main():
    Value = int(input("Enter number: "))

    Ans = CountDigit(Value)
    print("Count of digits:", Ans)


if __name__ == "__main__":
    main()