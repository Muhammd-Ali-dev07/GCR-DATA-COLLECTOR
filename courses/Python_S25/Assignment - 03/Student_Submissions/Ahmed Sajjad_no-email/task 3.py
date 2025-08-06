import os 
os.system("cls")

N=int(input("enter a number: "))
u=2
while u <=N:
    if u % 2 == 0:
        j=1
        while j <=u:
         print(u,end="")
         j+=1
    print()     
    u+=1            


