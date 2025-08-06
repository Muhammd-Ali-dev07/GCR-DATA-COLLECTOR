import os
os.system("cls")

# Task 1:

# balance = int(input("Enter Your Bank Balance : "))
# currency= input("Enter Your Currency : ")
# if currency=='PKR':
#     print("Your balance in Indian Rupees is :" , balance*0.30)
#     print("Your balance in USD is :" , balance*0.0035)
#     print("Your balance in Bangladeshi Taka is :" , balance*0.43)
# if currency==' INR':
#     print("Your balance in Pakistani Rupees is :" , balance*3.31)
#     print("Your balance in USD is :" , balance*0.012)
#     print("Your balance in Bangladeshi Taka is :" , balance*1.41)
# if currency=='USD':
#     print("Your balance in Pakistani Rupees is :" , balance*284.69)
#     print("Your balance in Indian Rupees is :" , balance*86.40)
#     print("Your balance in Bangladeshi Taka is :" , balance*121.90)
# if currency=='TAKA':
#     print("Your balance in Indian Rupees is :" , balance*0.71)
#     print("Your balance in USD is :" , balance*0.0082)
#     print("Your balance in Pakistani Rupees is :" , balance*2.34)

# Task 2:

# marks=int(input("Enter Your Marks :"))
# while not marks<=100:
#     print("Wrong Input")
#     marks=int(input("Enter Your Marks :"))
# if marks>=90:
#     print("You got A grade")
# if marks>=80 and marks <90 :
#     print("You got B grade")
# if marks>=70 and marks <80 :
#     print("You got C grade")
# if marks>=60 and marks <70 :
#     print("You got D grade")
# if marks<60 :
#     print("Try Again")

# Task 3:

# number = int(input("Enter Your Number :"))
# if number ==0:
#     print("Zero")
# if number >0:
#     print("Positive")
# if number <0:
#     print("Negative")

# Task 4:

# number = int(input("Enter Celsius: "))
# print("Fahrenheit:",number*9/5+32)

# Task 5:

# number1 = float(input("Enter First Number: "))
# number2 = float(input("Enter Second Number: "))
# operation =(input("Choose Operation (+,-,*,/): "))
# if operation =='+':
#     print(number1+number2)
# if operation =='-':
#     print(number1-number2)
# if operation =='*':
#     print(number1*number2)
# if operation =='/':
#     print(number1/number2)

# Task 6:

# K = int(input("K: "))
# count=1
# total_sum=0
# total_product=1
# while count<=K:
#     num=int(input("Enter Number " + str(count) + ": "))
#     total_sum=total_sum+num
#     total_product=total_product*num
#     count+=1
# print("Sum of", K, "numbers is: ", total_sum )
# print("Multiplication  result of", K, "number is: ", total_product)

# Task 7:

# number=int(input("Enter a number (1 to 20): "))
# count=1
# while not number<=20:
#     print("Wrong Input")
#     number=int(input("Enter a number (1 to 20): "))
# while count<=10:
#     x=number*count
#     print(number ,"x", count, "=", x)
#     count+=1

# Task no 8:

# number1=int(input("N1: "))
# number2=int(input("N2: "))
# if number1>number2:
#     print("Maximum : ",number1)
# if number2>number1:
#     print("Maximum : ",number2)

# Hacker Challenge 1 :

# number1=int(input("N1: "))
# number2=int(input("N2: "))
# number3=int(input("N3: "))
# number4=int(input("N4: "))
# number5=int(input("N5: "))
# if number1>number2 and number1>number3 and number1>number4 and number1>number5:
#     print("Maximum : ",number1)
# if number2>number1 and number2>number3 and number2>number4 and number2>number5:
#      print("Maximum : ",number2)
# if number3>number1 and number3>number2 and number3>number4 and number3>number5:
#      print("Maximum : ",number3)
# if number4>number1 and number4>number3 and number4>number2 and number4>number5:
#      print("Maximum : ",number4)
# if number5>number1 and number5>number3 and number5>number4 and number5>number2:
#      print("Maximum : ",number5)

# Hacker Challenge 2:

# Small=8
# Medium=12
# Large=16
# print("Pizza Menu")
# print("1. Small Pizza: $8")
# print("2. Medium Pizza: $12")
# print("3. Large Pizza: $16")
# size=input("What size pizza would you like? (Small/Medium/Large): ")
# quantity=int(input("How many pizzas would you like?: "))
# print("You ordered: ", quantity, size, ("Pizza"))
# if size =='Large':
#     print("Total cost: ", ("$"),Large*quantity )
# if size =='Small':
#     print("Total cost: ", ("$"),Small*quantity )
# if size =='Medium':
#     print("Total cost: ", ("$"),Medium*quantity )