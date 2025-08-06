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

start=int(input("enter a number: "))
end=int(input("enter a number: "))

print(f"Prime numbers between {start} and {end} are: ")

count=0
number=start
while number<=end:
    if isprime(number):
        print(number,end=" ")
        count+=1
    number+=2

print(f"the total prime number found: {count}")
