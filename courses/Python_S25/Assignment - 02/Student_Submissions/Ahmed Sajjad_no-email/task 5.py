import os
os.system("cls")

num=int(input("choose first number: "))
number=int(input("choose second number: "))
operation=(input("choose an operation(+,-,*,/ ): "))

add=("+")
subtract=("-")
multiply=("*")
divide=("/")

if operation == add :
    print("result:",num+number)


if operation == subtract :
    print("result:",num-number)


if operation == multiply :
    print("result:",num*number)


if operation == divide :
    print("result:",num/number)
