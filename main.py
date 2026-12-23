from utils.calculator import add_nums
if __name__ == "__main__":
    result = add_nums(5, 3)
    print(f"The sum is: {result}")

from utils.calculator import divide_nums
if __name__ == "__main__":  
    try:
        result = divide_nums(10, 2)
        print(f"The division result is: {result}")
    except ValueError as e:
        print(e)
from utils.calculator import subtract_nums
if __name__ == "__main__":  
    result = subtract_nums(10, 4)
    print(f"The difference is: {result}")

from utils.calculator import power_nums
if __name__ == "__main__":  
    result = power_nums(2, 3)
    print(f"The power result is: {result}")
from utils.calculator import multiply_nums
if __name__ == "__main__":  
    result = multiply_nums(6, 7)
    print(f"The product is: {result}")

    