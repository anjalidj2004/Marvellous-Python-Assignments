def Area(Length, Width):
    Ans = Length * Width
    return Ans


def main():
    Length = float(input("Enter length: "))
    Width = float(input("Enter width: "))

    Ans = Area(Length, Width)
    print("Area of rectangle:", Ans)


if __name__ == "__main__":
    main()