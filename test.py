def add(a, b):
    return a + b


def main():
    name = input("Enter your name: ")
    print(f"Welcome, {name}!")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Addition:", add(a, b))
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)


if __name__ == "__main__":
    main()