"""Simple calculator with separate operations for add, subtract, multiply, and divide."""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b, raise ValueError on zero division."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def parse_numbers(parts):
    if len(parts) != 2:
        raise ValueError("Expected two numeric values.")
    try:
        return float(parts[0]), float(parts[1])
    except ValueError:
        raise ValueError("Both values must be numbers.")


def print_help():
    print("Simple Calculator Commands:")
    print("  add a b       -> add a and b")
    print("  subtract a b  -> subtract b from a")
    print("  multiply a b  -> multiply a and b")
    print("  divide a b    -> divide a by b")
    print("  help          -> show this help text")
    print("  quit          -> exit")


def main():
    print("Welcome to the simple calculator.")
    print_help()

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
    }

    while True:
        user_input = input("\nEnter command: ").strip()
        if not user_input:
            continue

        parts = user_input.split()
        command = parts[0].lower()

        if command in ("quit", "exit"):
            print("Goodbye!")
            break
        if command == "help":
            print_help()
            continue

        if command not in operations:
            print(f"Unknown command: {command}")
            print_help()
            continue

        try:
            a, b = parse_numbers(parts[1:])
            result =  [command](a, b)
        except ValueError as error:
            print("Error:", error)
        else:
            print(f"Result: {result}")


if __name__ == "__main__":
    main()
