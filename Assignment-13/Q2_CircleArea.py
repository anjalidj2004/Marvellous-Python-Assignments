def Area(Radius, PI):
    Ans = PI * Radius * Radius
    return Ans


def main():
    Radius = float(input("Enter radius: "))

    Ans = Area(Radius, 3.14)
    print("Area of circle:", Ans)


if __name__ == "__main__":
    main()