import os
os.system("cls")

# A=int(input("enter value of A: "))
# B=int(input("enter value of B: "))

# print("before swapping: ")
# print("A=",A)
# print("B=",B)

# var=A
# A=B
# B=var

# print("after swapping: ")
# print("A=",A)
# print("B=",B)



A=int(input("enter value of A: "))
B=int(input("enter value of B: "))

print("before swapping: ")
print("A=",A)
print("B=",B)


A,B=B,A

print("after swapping: ")
print("A=",A)
print("B=",B)