# # try:
# #     f = open("data.txt")
# #     content = f.read()
# # except FileNotFoundError:
# #     print("File not found.")
# # else:
# #     print("File read successfully.")
# # finally:
# #     print("This will always run.")
# def withdraw(balance, amount):
#     if amount > balance:
#         raise ValueError("Insufficient funds")
#     return balance - amount
# def divide(a, b):
#     try:
#         result = a / b
#     except ZeroDivisionError:
#         return "Cannot divide by zero"
#     else:
#         return result
# def read_file(file_path):
#     try:
#         with open(file_path, 'r') as file:
#             return file.read()
#     except FileNotFoundError:
#         return "File not found"
# def calculate_square_root(x):
#     if x< 0:
#         raise ValueError("Cannot compute square root of negative number")
#     return x ** 0.5
# # calculate_square_root(-1)
# withdraw(200, 450)
# import logging

# logging.basicConfig(
#     filename="calculator.log",
#     level=logging.INFO,
#     format="%(asctime)s [%(levelname)s] %(message)s"
# )

# def divide(a, b):
#     logging.info(f"Dividing {a} by {b}")
#     try:
#         result = a / b
#         logging.info(f"Result: {result}")
#         return result
#     except ZeroDivisionError:
#         logging.error("Tried to divide by zero!")
#         return None

# divide(10, 2)
# divide(10, 0)
# print("Debug and Log module executed. Check calculator.log for details.")
# bug_hunt_fixed.py
import logging

# --- Logging configuration ---
logging.basicConfig(
    filename="bug_hunt.log",
    level=logging.DEBUG,  # capture DEBUG and above
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# --- Helper functions ---

def get_two_numbers():
    """
    Ask user for two numbers.
    Handles ValueError and logs errors.
    Returns (a, b) as floats or (None, None) if invalid.
    """
    logging.info("Requesting two numbers from user")

    try:
        a_str = input("Enter first number: ")
        b_str = input("Enter second number: ")

        logging.debug(f"User input: a='{a_str}', b='{b_str}'")

        a = float(a_str)
        b = float(b_str)
        logging.info(f"Converted input to floats: a={a}, b={b}")
        return a, b

    except ValueError as e:
        logging.error(f"Invalid number input: {e}")
        print("⚠ Please enter valid numeric values.")
        return None, None


def safe_divide(a, b):
    """
    Divide a by b with ZeroDivisionError handling + logging.
    """
    logging.debug(f"safe_divide called with a={a}, b={b}")
    try:
        result = a / b
        logging.info(f"Division result: {result}")
        return result
    except ZeroDivisionError as e:
        logging.error(f"Division by zero: {e}")
        print("⚠ Cannot divide by zero.")
        return None


def list_operations():
    """
    Demonstrates list access with IndexError handling.
    """
    numbers = [10, 20, 30]
    logging.info("Starting list_operations")
    logging.debug(f"numbers={numbers}")

    print("\n-- Part B1: List Operation --")
    print("Numbers:", numbers)

    try:
        index_str = input("Enter index to access (0-2 recommended): ")
        logging.debug(f"User index input: {index_str}")
        index = int(index_str)

        value = numbers[index]  # might raise IndexError
        logging.info(f"Accessed numbers[{index}] = {value}")
        print(f"numbers[{index}] =", value)

    except ValueError as e:
        logging.error(f"Non-integer index provided: {e}")
        print("⚠ Index must be an integer.")

    except IndexError as e:
        logging.error(f"IndexError in list_operations: {e}")
        print("⚠ Index out of range. Valid indices are 0, 1, 2.")


def dict_operations():
    """
    Demonstrates dict access with KeyError handling.
    """
    person = {"name": "Saif"}
    logging.info("Starting dict_operations")
    logging.debug(f"person={person}")

    print("\n-- Part B2: Dictionary Operation --")
    print("Current dictionary:", person)

    key = input("Enter key to access (e.g., 'name' or 'age'): ")
    logging.debug(f"User requested key: {key!r}")

    try:
        value = person[key]  # might raise KeyError
        logging.info(f"Accessed person[{key!r}] = {value!r}")
        print(f"person[{key!r}] =", value)

    except KeyError as e:
        logging.error(f"KeyError in dict_operations: {e}")
        print(f"⚠ Key '{key}' not found in dictionary.")


def read_file():
    """
    Demonstrates file reading with FileNotFoundError handling.
    """
    logging.info("Starting read_file")

    print("\n-- Part C: File Operation --")
    filename = input("Enter filename to open: ")
    logging.debug(f"User filename input: {filename!r}")

    try:
        with open(filename, "r") as f:
            content = f.read()
            logging.info(f"Successfully read file: {filename!r}")
            print("\nFile content:\n")
            print(content)

    except FileNotFoundError as e:
        logging.error(f"FileNotFoundError in read_file: {e}")
        print(f"⚠ File '{filename}' not found.")

    except OSError as e:
        logging.error(f"OSError in read_file: {e}")
        print(f"⚠ Some OS error occurred while reading '{filename}'.")


# --- Main flow ---

def main():
    logging.info("=== Bug Hunt Program Started ===")
    print("=== BUG HUNT (FIXED + LOGGING) ===")

    # Part A – Input & simple math
    print("\n-- Part A: Division --")
    a, b = get_two_numbers()
    if a is not None and b is not None:
        result = safe_divide(a, b)
        if result is not None:
            print("Result:", result)
        else:
            print("No result due to division error.")
    else:
        print("Skipping division due to invalid inputs.")

    # Part B – List / dictionary operations
    list_operations()
    dict_operations()

    # Part C – File operations
    read_file()

    logging.info("=== Bug Hunt Program Finished ===")


if __name__ == "__main__":
    main()
