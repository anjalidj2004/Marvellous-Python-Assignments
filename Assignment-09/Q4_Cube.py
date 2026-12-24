def Cube(No):
    Ans = No * No * No
    return Ans


def main():
    Value = int(input("Enter number: "))
    Ans = Cube(Value)
    print("Cube is:", Ans)

if __name__ == "__main__":
    main()