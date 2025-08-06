import os
os.system("cls")

k=int(input("how many numbers do you want: "))
sum=0
m=1
count=0

while count<k:
    number=int(input("enter anumber: "))
    sum=sum+number
    m=m*number
    count +=1

print("the sum of numbers: ",sum)
print("the multiplication of numbers: ",m)    
