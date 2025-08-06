import os
os.system("cls")

print("   :Pizza menu:   ")
print("1.small pizza: $8")
print("2.medium pizza: $12")
print("3.large pizza: $16")

size=input("which size you want.small/medium/large?: ")
Quantity=int(input("how many pizzas do you want?: "))


if size == ("small") :
    price=8
    total=price*Quantity


if size == ("medium"):
    price=12
    total=price*Quantity


if size == ("large"):
    price=16
    total=price*Quantity

print("\n------Order Summry------")
print("pizza size:",size.capitalize()) 
print("Quantity    :", Quantity)
print("total cost  :$", price * Quantity)

