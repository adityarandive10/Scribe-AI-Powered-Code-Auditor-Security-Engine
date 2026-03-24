
def calculate_factorial(num: int) -> None:
    """
    Calculate the factorial of a given number and print the results.
    
    Args:
    num (int): The number to calculate the factorial for.
    """
    
    # Check if the number is negative
    if num < 0:
        print("Number is less than 0. Factorial is not defined for negative numbers.")
        return
    
    # Check if the number is zero
    elif num == 0:
        print("The number is zero. The factorial of 0 is 1.")
        
    # Calculate and print the factorial
    else:
        fact = 1
        for i in range(1, num + 1):
            fact *= i
            print(fact)

# Test the function
num = 5
calculate_factorial(num)
