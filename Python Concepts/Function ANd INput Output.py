def calculate_sum(a, b):
    return a + b

def main():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    # Calculating the sum using the function
    result = calculate_sum(num1, num2)

    # Outputting the result
    print(f"The sum of {num1}+{num2}={result}")

if __name__ == "__main__":
    main()
