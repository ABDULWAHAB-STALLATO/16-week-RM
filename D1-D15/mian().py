import MATH_UTILS 

def main():
    print("MATH_UTILS module testing from main.py!")

    print("Add:", MATH_UTILS.add(5, 3))
    print("Subtract:", MATH_UTILS.subtract(5, 3))
    print("Multiply:", MATH_UTILS.multiply(5, 3))

    print("Divide (safe, 5 / 0):", MATH_UTILS.divide(5, 0))
    print("Divide (unsafe, 5 / 2):", MATH_UTILS.divide(5, 2, safe=False))

    print("Power (5^3):", MATH_UTILS.power(5, 3))
    print("Power (5^2 default):", MATH_UTILS.power(5))

    print("Square Root of 16:", MATH_UTILS.sqrt(16))

    print("Factorial of 5:", MATH_UTILS.factorial(5))

    print("Is Even (4):", MATH_UTILS.is_even(4))
    print("Is Odd (5):", MATH_UTILS.is_odd(5))

    numbers = [1, 2, 3, 4, 5,6,7,8,9,10]
    total, avg = MATH_UTILS.sum_and_average(numbers)
    print("Numbers:", numbers)
    print("Sum and Average:", total, avg)
    print(MATH_UTILS.sum_and_average([10,20,30,40,50]))
    print(MATH_UTILS.power(exponent=3,base=2))
    


if __name__ == "__main__":
    main()
