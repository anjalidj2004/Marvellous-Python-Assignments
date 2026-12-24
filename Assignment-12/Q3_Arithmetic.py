def Arithmetic(No1, No2):
    Add = No1 + No2
    Sub = No1 - No2
    Mul = No1 * No2
    Div = No1 / No2

    return Add, Sub, Mul, Div

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans = Arithmetic(No1, No2)

    print("Addition is:", Ans[0])
    print("Subtraction is:", Ans[1])
    print("Multiplication is:", Ans[2])
    print("Division is:", Ans[3])

if __name__ == "__main__":
    main()