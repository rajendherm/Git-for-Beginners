def add_nums(a,b):
    """returns the sum of two numbers"""
    return a+b
def divide_nums(a,b):
    """returns the quotient of two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a/b

def subtract_nums(a,b):
    """returns the difference of two numbers"""
    return a-b

def power_nums(a,b):
    """returns the result of raising a to the power of b"""
    return a**b

def multiply_nums(a,b):
    """returns the product of two numbers"""
    return a*b
