import os
os.system("cls")


marks = input("enter Your marks: ")
marks=int(marks)

while marks>100 or marks<0:
    print("wrong input....")
    marks = input("enter Your marks: ")
    marks=int(marks)
    


if marks>=90 and marks<=100:
    print("you got A ..")

if marks>=80 and marks<90:
    print("you got B")    


if marks>=70 and marks<80:
    print("you got c")    


if marks>=60 and marks<70:
    print("you got D")    

       
if marks<60:
    print("its okay , try again....")    
