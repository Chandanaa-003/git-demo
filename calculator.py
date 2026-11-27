"""Simple command-line calculator supporting basic arithmetic operations."""

import sys


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a: float, operator: str, b: float) -> float:
    """Evaluate a binary arithmetic expression."""
    operation = OPERATIONS.get(operator)
    if operation is None:
        supported = ", ".join(OPERATIONS.keys())
        raise ValueError(f"Unsupported operator '{operator}'. Use one of: {supported}")
    return operation(a, b)


def format_result(value: float) -> str:
    """Format whole-number floats without trailing '.0'."""
    if value.is_integer():
        return str(int(value))
    return str(value)


def evaluate_expression(expr: str) -> str:
    """Parse and evaluate a space-separated expression like '10 + 5'."""
    parts = expr.strip().split()
    if len(parts) != 3:
        raise ValueError("Enter an expression in the format: <number> <operator> <number>")

    left_str, operator, right_str = parts
    try:
        left = float(left_str)
        right = float(right_str)
    except ValueError as exc:
        raise ValueError("Both operands must be valid numbers.") from exc

    result = calculate(left, operator, right)
    return format_result(result)


def main() -> int:
    """Run the calculator in single-expression CLI mode or interactive mode."""
    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
        try:
            print(evaluate_expression(expr))
            return 0
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

    print("Simple Calculator (enter 'q' to quit)")
    print("Format: <number> <operator> <number>  (operators: +, -, *, /)")

    while True:
        try:
            user_input = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_input:
            continue
        if user_input.lower() in {"q", "quit", "exit"}:
            break

        try:
            print(evaluate_expression(user_input))
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
