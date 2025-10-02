import sys
from calculator import operations

def main():
    print("This is the dev branch")
    
    if len(sys.argv) != 4:
        print("Usage: python -m calculator.cli <operation> <num1> <num2>")
        sys.exit(1)

    op, num1, num2 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])

    try:
        if op == "add":
            result = operations.add(num1, num2)
        elif op == "subtract":
            result = operations.subtract(num1, num2)
        elif op == "multiply":
            result = operations.multiply(num1, num2)
        elif op == "divide":
            result = operations.divide(num1, num2)
        else:
            print(f"Unknown operation: {op}")
            sys.exit(1)

        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

