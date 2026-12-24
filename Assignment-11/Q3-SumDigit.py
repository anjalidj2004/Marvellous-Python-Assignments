
def SumDigit(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum


def main():
    Value = int(input("Enter number: "))

    Ans = SumDigit(Value)
    print("Sum of digits:", Ans)


if __name__ == "__main__":
    main()