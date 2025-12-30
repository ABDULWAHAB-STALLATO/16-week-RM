# MATH_UTILS.py

def add(a, b):
    """Return the sum of a and b."""
    return a+b


def subtract(a, b):
    """Return a - b."""
    return a-b


def multiply(a, b):
    """Return the product of a and b."""
    return a*b


def divide(a, b, safe=True):
    """
    Divide a by b.

    If safe=True and b == 0, return None instead of raising an error.
    """
    if safe and b == 0:
       return None
    return a / b


def power(base, exponent=2):
    """Return base ** exponent. Default exponent is 2 (square)."""
    return base**exponent


def sqrt(x):
    """Return the square root of x. For now, you can use x ** 0.5."""
    return x**0.5


def factorial(n):
    """
    Return n! for a non-negative integer n.

    You can implement using a loop.
    """
    if n<0:
        return None
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact    
        

def is_even(n):
    """Return True if n is even, False otherwise."""
    if n%2==0:
        return True
    else:
        return False

def is_odd(n):
    """Return True if n is odd, False otherwise."""
    if n%2!=0:
        return True
    else:
        return False



def sum_and_average(numbers):
    """
    Return both sum and average of a list of numbers.

    Example:
        total, avg = sum_and_average([1, 2, 3])
    """
    total=sum(numbers)
    avg=total/len(numbers)
    return total, avg

if __name__ == "__main__":
    print("MATH_UTILS module testing!")
    print("Add:", add(5, 3))
    print("Subtract:", subtract(5, 3))
    print("Multiply:", multiply(5, 3))
    print("Divide:", divide(5, 0))
    print("Power:", power(5, 3))
    print("Square Root:", sqrt(16))
    print("Factorial:", factorial(5))
    print("Is Even (4):", is_even(4))
    # print("Is Odd (5):", is_odd(5))
    total, avg = sum_and_average([1, 2, 3, 4, 5])
    print("Sum and Average:", total, avg)