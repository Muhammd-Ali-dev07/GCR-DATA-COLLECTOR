import os
os.system("cls")

def iscomposite(number):
    if(number<1):
        return False
    if(number==2):
        return False
    if(number %2==0):
        return True
    

number=int(input("enter a number: "))

if iscomposite(number):
    print(f"This is a composite number: ",number )
else:
    print(f"This is not a compositive number: ",number)

