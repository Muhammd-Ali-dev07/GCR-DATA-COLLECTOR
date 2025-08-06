import os 
os.system("cls")

number1=int(input("enter a number: "))
number2=int(input("enter a number: "))
number3=int(input("enter a number: "))
number4=int(input("enter a number: "))
number5=int(input("enter a number: "))


largest=number1

if number2 > largest:
    largest=number2


if number3 > largest:
    largest=number3


if number4 > largest:
    largest=number4   


if number5 > largest:
    largest=number5


print("The maxium number is:",largest)    