"""A simple calculator demo supporting basic arithmetic operations."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers.

    Raises:
        ValueError: If divisor is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main() -> None:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("Simple Calculator")
    print("Supported operations: +, -, *, /")
    print()

    try:
        a = float(input("Enter first number: "))
        op = input("Enter operation (+, -, *, /): ").strip()
        b = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    func = operations.get(op)
    if func is None:
        print(f"Error: Unknown operation '{op}'")
        return

    try:
        result = func(a, b)
        print(f"{a} {op} {b} = {result}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
