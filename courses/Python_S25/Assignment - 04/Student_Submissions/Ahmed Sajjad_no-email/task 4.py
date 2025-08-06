import os
os.system("cls")

def isprime(number):
    if number<=1:
        return False
    if number==2:
        return True
    if number%2==0:
        return False
    return True

number=int(input("enter a number: "))

if isprime(number):
    print(f"This is a prime number: ",number)  
else:
    print(f"This is not a prime number: ",number)  
