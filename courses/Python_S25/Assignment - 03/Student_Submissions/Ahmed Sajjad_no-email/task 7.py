import os
os.system("cls")

marks=int(input("enter your marks: "))
while marks>100 or marks<0:
    print("wrong marks!!!!")
    marks=int(input("enter your marks: "))

else:
    if marks>95 and marks<100:
        print(f"marks : {marks}")
        print("grade : A+") 
        print("performance : Outstanding!!!")  
        print("GPA : 4.0")


    if marks>90 and marks<94:
        print(f"marks : {marks}")
        print("grade : A") 
        print("performance : Excellent!!!")  
        print("GPA : 3.7")    


    if marks>85 and marks<89:
        print(f"marks : {marks}")
        print("grade : B+") 
        print("performance : great job,keep improving!!!")  
        print("GPA : 3.3")    



    if marks>80 and marks<84:
        print(f"marks : {marks}")
        print("grade : B") 
        print("performance : Welldone!!!")  
        print("GPA : 3.0")



    if marks>75 and marks<79:
        print(f"marks : {marks}")
        print("grade : C+") 
        print("performance : not bad,but you can do better!!!")  
        print("GPA : 2.7")




    if marks>70 and marks<74:
        print(f"marks : {marks}")
        print("grade : C") 
        print("performance : Average performance!!!")  
        print("GPA : 2.3")
            



    if marks>65 and marks<69:
        print(f"marks : {marks}")
        print("grade : D+") 
        print("performance : Need to work harder!!!")  
        print("GPA : 2.0")




    if marks>60 and marks<64:
        print(f"marks : {marks}")
        print("grade : D") 
        print("performance : Below average!!!")  
        print("GPA : 1.7")




    if marks<60:
        print(f"marks : {marks}")
        print("grade : E") 
        print("performance : Don't give up,try again!!!")  
        print("GPA : 0.0")








































































