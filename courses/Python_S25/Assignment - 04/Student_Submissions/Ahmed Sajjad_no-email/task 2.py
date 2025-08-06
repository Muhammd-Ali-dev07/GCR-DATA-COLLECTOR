import os
os.system("cls")

def multiply(N,K):
    result=1
    count=0
    while count<K:
        result=multiply(result,N)
        count+=1
    return result    



N=int(input("enter number 1: "))
K=int(input("enter number 2: "))

result= (N, K)

print("result:",result)    
