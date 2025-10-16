class NegativeNumberError(Exception):
    """Custom exception for negative numbers"""
    pass

def check_numbers(num):
    if num < 0:
        raise NegativeNumberError("Negative numbers are not allowed")
    else:
        print("Number is valid")

try:
    check_numbers(-10)  
except NegativeNumberError as e:
    print(f"Error: {e}")
