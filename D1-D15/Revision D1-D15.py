"""
=========================================================
PYTHON MASTER REVISION SCRIPT (DAY 1 → DAY 15)
Author: Abdul Wahab
Email: abdulwahabawan007007@gmail.com
Purpose:
- Revise all Python fundamentals in one place
- Demonstrate real-world usage patterns
=========================================================
"""

# =========================================================
# DAY 1 — BASIC SETUP & FIRST PRINT
# =========================================================

print("Hello World!")  # Basic output check (env + interpreter working)


# =========================================================
# DAY 2 — VARIABLES, DATA TYPES, INPUT / OUTPUT
# =========================================================

# Primitive data types
name: str = "ABDULWAHAB"
age: int = 25
height: float = 5.9
is_student: bool = True

# Output using f-strings (BEST PRACTICE)
print(f"Name: {name}, Age: {age}, Height: {height}, Student: {is_student}")

# Input always returns STRING
user_age = input("Enter your age: ")

# Type casting
user_age = int(user_age)
print(f"Your age after casting: {user_age}")


# =========================================================
# DAY 3 — CONDITIONALS & LOOPS
# =========================================================

# Conditional logic
if user_age >= 18:
    print("You are an adult")
elif user_age >= 13:
    print("You are a teenager")
else:
    print("You are a child")

# For loop
for i in range(3):
    print(f"For loop iteration: {i}")

# While loop
count = 0
while count < 3:
    print(f"While loop count: {count}")
    count += 1

# break & continue
for num in range(5):
    if num == 3:
        break  # stops loop
    if num == 1:
        continue  # skips this iteration
    print(f"Number: {num}")


# =========================================================
# DAY 4 — FUNCTIONS (CORE FOUNDATION)
# =========================================================

def add(a: int, b: int) -> int:                         #FUNCTION WITH TYPE HINTS AND RETURN TYPE
    """
    Adds two numbers and returns result
    """
    return a + b


def greet(name: str, msg: str = "Hello") -> None:       #SETTING DEFAULT ARGUMENT 
    """
    Demonstrates default arguments
    """
    print(f"{msg}, {name}")


def total_sum(*numbers: int) -> int:              #VARIABLE ARGUMENTS(MORE THAN ONE ARGUMENT)
    """
    Demonstrates *args (variable arguments)
    """
    return sum(numbers)


def print_user_info(**info) -> None:               #BASICALLY DICTIONARY AS ARGUMENT
    """
    Demonstrates **kwargs (keyword arguments)
    """
    for key, value in info.items():
        print(f"{key}: {value}")


# Function usage
print(add(5, 10))
greet("Ali")
print(total_sum(1, 2, 3, 4))
print_user_info(city="Lahore", country="Pakistan", age=25)


# =========================================================
# DAY 5 — INTEGRATION PRACTICE (FUNCTION + LOOP)
# =========================================================

def celsius_to_fahrenheit(celsius: float) -> float:
    return (celsius * 9 / 5) + 32


temps = [0, 20, 30]
for t in temps:
    print(f"{t}°C = {celsius_to_fahrenheit(t)}°F")


# =========================================================
# DAY 6 — STRINGS (IMMUTABLE OBJECTS)
# =========================================================

raw_text = "   Hello Python World   "

# String methods
clean_text = raw_text.strip().lower().replace("python", "data science")
print(clean_text)

# Splitting & joining
words = clean_text.split()
print(words)
joined = "-".join(words)
print(joined)


# =========================================================
# DAY 7 — LISTS & TUPLES
# =========================================================

# List (mutable)
fruits = ["apple", "banana"]
fruits.append("mango")
fruits.insert(1, "orange")     #APPLE ORANGE BANANA MANGO

# List iteration
for fruit in fruits:
    print(fruit)

# Tuple (immutable)
coordinates = (33.6844, 73.0479)
print(coordinates[0])


# =========================================================
# DAY 8 — SETS & DICTIONARIES
# =========================================================

# Set removes duplicates
numbers = {1, 2, 2, 3, 4}
print(numbers)

# Dictionary
student = {
    "name": "Ali",
    "age": 21,
    "grades": [85, 90, 88]
}

# Dictionary iteration
for key, value in student.items():   #DICT.ITEMS() METHOD-> [(KEY,VALUE) PAIR]
    print(key, value)

# Word frequency example
sentence = "python is easy and python is powerful"
freq = {}

for word in sentence.split():
    freq[word] = freq.get(word, 0) + 1

print(freq)

# CH frequency example
sentence = "python is easy and python is powerful"
freq = {}

for CH in "".join(sentence.split()):
    freq[CH] = freq.get(CH, 0) + 1

print(freq)


# =========================================================
# DAY 9 — FILE I/O (READ & WRITE)
# =========================================================

log_file = "app_log.txt"

# Writing to file
with open(log_file, "w") as f:       #OTHER METHOD F=OPEN('FILE_NAME','MODE')->BUT NOT CLOSE FILE AFTER OPERATION
    f.write("Application Started\n")

# Appending to file
with open(log_file, "a") as f:
    f.write("Processing Data IN FILE...\n")

# Reading file
with open(log_file, "r") as f:
    content = f.read()

print(content)


# =========================================================
# DAY 10 — JSON & MODULES
# =========================================================

import json
import math

data = {
    "user": name,
    "age": age,
    "scores": [90, 85, 88]
}

# Save JSON
with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

# Load JSON
with open("data.json", "r") as f:
    loaded_data = json.load(f)

print("JSON DATA:",loaded_data)

# Module usage
print(int(math.sqrt(16)))


# =========================================================
# DAY 11 — FUNCTION RETURN PATTERNS
# =========================================================

def min_max(numbers: list) -> tuple:
    return min(numbers), max(numbers)

mn, mx = min_max([3, 7, 1, 9])
print(f"Min: {mn}, Max: {mx}")


# =========================================================
# DAY 12 — COMPREHENSIONS & GENERATORS
# =========================================================

# List comprehension
squares = [x ** 2 for x in range(5)]
print(squares)

# Dictionary comprehension
length_map = {word: len(word) for word in words}
print(length_map)

# Generator expression (memory efficient)
gen = (x ** 2 for x in range(3))
for val in gen:
    print(val)


# =========================================================
# DAY 13 — OOP BASICS
# =========================================================

class BankAccount:
    def __init__(self, owner: str, balance: float = 0):         #CONSTRUCTOR METHOD  SELF INITIALIZING OBJECT PROPERTIES
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient funds")

    def __str__(self):
        return f"{self.owner}'s balance: {self.balance}"


account = BankAccount("Ali", 1000)
account.deposit(500)
account.withdraw(300)
print(account)


# =========================================================
# DAY 14 — INHERITANCE & OVERRIDING
# =========================================================

class SavingsAccount(BankAccount):                          #INHERITING BANKACCOUNT CLASS
    def apply_interest(self, rate: float):
        self.balance += self.balance * rate

    def withdraw(self, amount: float):            #OVERRIDING WITHDRAW METHOD
        if amount <= self.balance:  
            self.balance -= amount*1.02  # 2% penalty on withdrawal
        else:
            print("Insufficient funds")
                                                          #WE CAN ALSO HAVE OWN CONSTRUCTOR USING DEF __INIT__ METHOD
                                                          #AND CALL PARENT CONSTRUCTOR USING SUPER().INIT()
savings = SavingsAccount("Ali", 2000)
savings.apply_interest(0.05)
print(savings)
savings.withdraw(500)
print(savings)


# =========================================================
# DAY 15 — DEBUGGING & LOGGING
# =========================================================

import logging

logging.basicConfig(
    filename="debug.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    result = int("abc")  # will fail
except ValueError as e:
    logging.error("Conversion failed", exc_info=True)
    print("Handled conversion error safely")

logging.info("Program completed successfully")


# =========================================================
# MAIN GUARD (BEST PRACTICE)
# =========================================================

def main():
    print("Main function executed safely")

if __name__ == "__main__":
    print(__name__)
    main()
