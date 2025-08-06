import os 
os.system("cls")

import turtle 
t=turtle.Turtle()



a=10
b=10 
count=0

for _ in range(8):

    for _ in range(4):
        t.forward(a)
        t.left(90)


    c = b
    b = a+b
    a = c    
 
    
    




    