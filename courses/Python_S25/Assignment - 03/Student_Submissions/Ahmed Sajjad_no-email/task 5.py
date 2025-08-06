import os
os.system("cls")

R=int(input("enter a number(1 to 10): "))
while R>10:
    print("enter correct number!!!!")
    R=int(input("enter number again(1 to 10): "))

else:
    i=1
    while i<=R:
        k=1
        while k<=R:
            print(f"{i}x{k}={i*k}",end="\t")
            k+=1
        i+=1    
