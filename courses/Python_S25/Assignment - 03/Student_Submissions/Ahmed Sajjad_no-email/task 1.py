import os
os.system("cls")

A=int(input("enter number (A): "))
B=int(input("enter number (B): "))
os.system("cls")

print("Before swaping")
print(f"A={A} , B={B}")

T = A
A = B
B = T

print("After swaping: ")
print(f"A={A} , B={B}")