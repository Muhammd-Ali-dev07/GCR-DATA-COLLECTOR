import os
os.system("cls")

S=int(input("enter a number ascending order pattern: "))
r=1
while r <=S:
    c=1
    n=1
    while c <=r:
        print(n, end=" ")
        n+=2
        c+=1
    print()    
    r+=1    