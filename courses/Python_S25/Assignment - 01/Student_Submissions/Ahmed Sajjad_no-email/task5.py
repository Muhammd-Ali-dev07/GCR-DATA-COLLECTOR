import os
os.system("cls")

import turtle

t=turtle.Turtle()
length=50.0

j=0
while j<8:
    i=0

    while i<4:
        t.forward(50)
        t.left(90)
        i += 1

    t.right(45)
    j+=1