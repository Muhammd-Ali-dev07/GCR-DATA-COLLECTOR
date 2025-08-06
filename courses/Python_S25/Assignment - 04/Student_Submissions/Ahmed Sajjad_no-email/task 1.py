import os 
os.system("cls")


def add(A,B):
    return A+B

def multiply(A,B):
    return A*B


print("enter two numbers for addition and multiplication")
A=int(input("enter number 1: "))
B=int(input("enter number 2: "))


sum_result=add(A,B)
product_result=multiply(A,B)


print(f"the sum of {A}+{B}={sum_result} ")
print(f"the product of {A}*{B}={product_result} ")





