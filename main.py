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

    