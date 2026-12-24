def DisplayBinary(No):
    Binary = ""

    while No > 0:
        Digit = No % 2
        Binary = str(Digit) + Binary
        No = No // 2

    print(Binary)


def main():
    Value = int(input("Enter number: "))

    DisplayBinary(Value)


if __name__ == "__main__":
    main()