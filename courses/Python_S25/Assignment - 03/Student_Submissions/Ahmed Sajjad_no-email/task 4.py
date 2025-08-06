import os 
os.system("cls")

N=int(input("enter a number for descending order triangular pattern: "))
count = N
while count >=1:
    k=count
    while k >=1:
        print(k, end=" ")    
        k-=1

    print()
    count-=1





