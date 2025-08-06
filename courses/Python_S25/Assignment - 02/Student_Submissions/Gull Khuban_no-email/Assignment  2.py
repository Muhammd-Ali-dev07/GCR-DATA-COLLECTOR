import os   
os.system("cls")

# TASK 1:
bank_balance = float(input("Bank Balance: "))
current_currency = input("Your Currency: ").upper()
exchange_rates = {
     "PKR":{
         "INR": 0.33,
         "USD": 0.003,
         "TAKA": 0.42,
     },
 }

if current_currency == "PKR":
      balance_inr = bank_balance*exchange_rates["PKR"]["INR"]
      balance_usd = bank_balance*exchange_rates["PKR"]["USD"]
      balance_taka = bank_balance*exchange_rates["PKR"]["TAKA"]

      print(f"Your balance in Indian Rupees is: {balance_inr:.3f} ")
      print(f"Your balance in  USD is: {balance_usd:.3f} ")
      print(f"Your balance in Bangladeshi Taka is: {balance_taka:.3f} ")

# TASK 2:
while True:
    try:
        number = int(input("Enter number: "))
        if number < 0 or number > 100:
            print("Wrong input")
        elif number >= 90:
            print("You got A grade")
            break
        elif number >= 80 and number < 90:
            print("You got B grade")
            break
        elif number >= 70 and number < 80:
            print("You got C grade")
            break
        elif number >= 60 and number < 70:
            print("You got D grade")
            break
        else: # number < 60
            print("Try Again")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
 
# TASK 3:
number = float(input("Enter a number: "))

if number > 0:
    print("positive")
elif number < 0:
    print("negative")
else:
    print("zero")

# TASK 4:
celsius = float(input("Enter Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print(f"Fahrenheit: {fahrenheit}")

# TASK 5:
def calculator():
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    while True:
        operation = input("Choose operation (+, -, *, /): ")
        if operation in ['+', '-', '*', '/']:
            break
        else:
            print("Invalid operation. Please choose from +, -, *, /.")

    while True:
        try:
            num2 = float(input("Enter the second number: "))
            if operation == '/' and num2 == 0:
                print("Error: Cannot divide by zero.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a number.")

    result = 0
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2

    print(f"Result: {result}")

calculator()

# TASK 6:
try:
    K = int(input("Enter a number K: "))
except ValueError:
    print("Invalid input. Please enter an integer for K.")
    exit()

total_sum = 0
total_product = 1

for i in range(1, K + 1):
    try:
        num = int(input(f"Enter number N{i}: "))
        total_sum += num
        total_product *= num
    except ValueError:
        print(f"Invalid input for N{i}. Please enter an integer.")
        exit()

print(f"Sum of {K} numbers is: {total_sum}")
print(f"Multiplication result of {K} numbers is: {total_product}")

# TASK 7:
def generate_multiplication_table():
    while True:
        try:
            num = int(input("Enter the number for which you want the multiplication table (1-20): "))
            if 1 <= num <= 20:
                break
            else:
                print("Invalid input. Please enter a number between 1 and 20.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

    print(f"\nMultiplication Table for {num}:")
    for i in range(1, 11):
        product = num * i
        print(f"{num} x {i} = {product}")

generate_multiplication_table()

# TASK 8:


 



# HACKER CHALLENGE:

# print("Hacker Challenge:")
# print("Ordering pizza should be fun! Create a simple pizza ordering program.")
# print("Write a program that:")

# print("\nPizza Menu:")
# print("1. Small Pizza: $8")
# print("2. Medium Pizza: $12")
# print("3. Large Pizza: $16")

# pizza_prices = {
#     "small": 8,
#     "medium": 12,
#     "large": 16
# }

# while True:
#     size_input = input("What size pizza would you like? (Small/Medium/Large): ").lower()
#     if size_input in pizza_prices:
#         break
#     else:
#         print("Invalid size. Please choose Small, Medium, or Large.")

# while True:
#     try:
#         quantity_input = int(input("How many pizzas would you like?: "))
#         if quantity_input > 0:
#             break
#         else:
#             print("Please enter a positive number of pizzas.")
#     except ValueError:
#         print("Invalid input. Please enter a number.")

# total_cost = pizza_prices[size_input] * quantity_input

# print(f"\nYou ordered: {quantity_input} {size_input.capitalize()} Pizzas")
# print(f"Total cost: ${total_cost}")
# print("Enjoy your pizza!")