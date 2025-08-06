import os
os.system("cls")

number=int(input("enter a number from 1 to 20 for multiplication table: "))

while number>20:
    print("wrong input...enter number again...")
    number=int(input("enter a number from 1 to 20 for multiplication table: "))

for n in range(1,11):
    print(number,'x',n,'=',number*n)

