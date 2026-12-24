def SumNatural(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    return Sum


def main():
    Value = int(input("Enter number: "))
    Ans = SumNatural(Value)
    print("Sum is:", Ans)


if __name__ == "__main__":
    main()