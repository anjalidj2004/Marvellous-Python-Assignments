def Square(No):
    Ans = No * No
    return Ans

def main():  
    Value = int(input("Enter number: "))
    Ans = Square(Value)
    print("Square of No is : ", Ans)

if __name__ == "__main__":
    main()