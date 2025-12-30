import math
def add(a,b):
    return a+b
def difference(a,b):
    return a-b
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return  result  
def product(a,b):
    return a*b
def floor_division(a,b):
    return a//b
def float_divison(a,b):
    return a/b
def modulus(a,b):    
    return a%b
def power(a,b):
    return a**b
def show_operations():
    print("""
    Available Operations:
      +   → Addition
      -   → Subtraction
      *   → Multiplication
      //  → Floor Division
      /   → Float Division
      %   → Modulus
      first! → Factorial of first number
      second! → Factorial of second number
      power → a ** b
      sqFirst → √a
      sqSecond → √b
    """)

operation="yes"
while operation=="yes":
    first_num=int(input("Enter first number: "))
    second_num=int(input("Enter second number: "))
    show_operations()
    select_operation=input("Select an operation from the above list: ").strip()
    if select_operation=="+":
        print("Sum is:", add(first_num,second_num))
    elif select_operation=="-":
        print("Difference is:", difference(first_num,second_num))
    elif select_operation=="*":
        print("Product is:", product(first_num,second_num))
    elif select_operation=="//":
        if second_num==0:
            print("Error: Division by zero is not allowed.")
        else:
            print("Floor Division is:", floor_division(first_num,second_num))
    elif select_operation=="/":
        if second_num==0:
            print("Error: Division by zero is not allowed.")    
        else:
            print("Float Division is:", float_divison(first_num,second_num))
    elif select_operation=="%":
        if second_num==0:
            print("Error: Division by zero is not allowed.")   
        else: 
            print("Modulus is:", modulus(first_num,second_num))
    elif select_operation=="first!":
        if first_num<0:
            print("Error: Factorial of negative number is not defined.")  
        else:  
            print("Factorial of first number is:", factorial(first_num))
    elif select_operation=="second!":
        if second_num<0:
            print("Error: Factorial of negative number is not defined.")
        else:
            print("Factorial of second number is:", factorial(second_num))
    elif select_operation=="power":
        print("First number raised to second number is:", power(first_num,second_num))
    elif select_operation=="sqFirst":
        if first_num<0:
            print("Error: Square root of negative number is not defined in real numbers.")
        else:
            print("Square root of first number is:", math.sqrt(first_num))
    elif select_operation=="sqSecond":
        if second_num<0:
            print("Error: Square root of negative number is not defined in real numbers.")
        else:
             print(f"Square root of second number is:{math.sqrt(second_num)}")
    else:
        print("Invalid Operation Selected.")
    operation=input("Do you want to perform another operation? (yes/no): ").strip().lower()



























# def even_odd(n):                                                                 PRACTICE
#     if n % 2 == 0:
#        print("Even") 
#     else:
#        print("Odd")
         
# def sum(a,b,c):
#     return a+b+c

# def max(a,b,c):
#     if a>=b and a>=c:
#         return a
#     elif b>=a and b>=c:
#         return b
#     else:
#         return c

# def greet(name="yomolopo"):
#     print(f"Hello, {name}!")
    
# def sum(*arr):
#     total=0
#     for i in arr:                                                         
#         total+=i    
#     return total

# def show_info(**data):
#     # data is a dict
#     for key, value in data.items():
#         print(f"{key}: {value}")

    
# greet("Alice")
# greet()  # uses default name
# even_odd(10)
# even_odd(7)
# print("Sum is:", sum(5, 10, 15))
# print("Max is:", max(10, 20, 15))          
# print("Sum of multiple numbers is:", sum(1, 2, 3, 4, 5))
# show_info(name="Bob", age=25, country="USA")
# wahab_data={
#     "name": "Wahab",
#     "age": 23,
#     "country": "Nigeria",
#     "profession": "Developer"
# }
# show_info(**wahab_data )hehe
