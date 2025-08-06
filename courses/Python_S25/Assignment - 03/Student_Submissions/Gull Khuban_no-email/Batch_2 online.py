import os   
os.system("cls")
A=int(input("Enter a number:"))
B=int(input("Enter a number:"))
temp=A
A=B
B=temp
print("Value of A after swapping is",A)
print("Value of B after swapping is",B)

N=int(input("Enter a number:"))
mn,mx =N,N
for i in range(4):
    N=int(input("Enter a number:"))
    if mx<N:
        mx =N
    if mn>N:
        mn = N
print("The maximum number is:",mx)
print("The minimum number is:",mn) 

n = 6
i = 2
while i <=n:
    j=0 
    while j < i:
        print(i, end="")
        j+=1
    print()
    i += 2  
    

def print_decending_pattren(n):
    for i in range(n,0,-1):
        for j in range(i,0,-1):
            print(j,end=" ")
        print()

num = int(input("Enter a number N:"))

print_decending_pattren(num)

N =3
for x in range(1,N+1):
    for j in range(1, N + 1):
        print(f"{x}x{j}={x*j:<8}", end="")
    print()

def print_pattern(rows):
    for w in range(1, rows +1):
        current_line = []
        for z in range(1,2 * w,2):
           current_line.append(str(z))
        print(" ".join(current_line))

print_pattern(4)

marks = 87
if marks >=90:
    grade ="A+"
    gpa = 4.0
elif marks >= 85:
    grade ="A"
    gpa = 3.7
elif marks >= 80:
    grade ="B+"
    gpa = 3.3
elif marks >= 75:
    grade ="B"
    gpa = 3.0
elif marks >= 70:
    grade ="C+"
    gpa = 2.7
elif marks >= 65:
    grade ="c"
    gpa = 2.3
elif marks >= 60:
    grade ="D+"
    gpa = 2.0
elif marks >= 50:
   grade ="D"
   gpa = 1.0
else:
    grade ="F"
    gpa = 0.0

if marks >=80:
    perfomance = "GOOD job! Keep improving!"
else:
    perfomance = "Need Improvement!!"

print(f"Marks: {marks}")
print(f"Grade: {grade}")
print(f"perfomance: {perfomance}")
print(f"GPA: {gpa}")

