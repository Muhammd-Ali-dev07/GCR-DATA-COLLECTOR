import os 
os.system("cls")

import turtle

t=turtle.Turtle()


i=0
length=(60)

t.penup()

t.goto(-60, 0)
t.pendown()

while i!=3:
    t.left(120)
    t.forward(length)
    i+=1


t.penup()
t.goto(-40, 0)
t.pendown()

i=0
length=(50)

while i!=4:
    t.forward(length)
    t.left(90)
    i+=1


i=0
length=(40)

t.penup()
t.goto(40, 0)
t.pendown()
while i!=5:
    t.forward(length)
    t.left(72)
    i+=1


i=0
length=(35)
t.penup()
t.goto(120, 0)
t.pendown()
while i!=6:
    t.forward(length)
    t.left(60)
    i+=1



i=0
length=(30)
t.penup()
t.goto(200, 0)
t.pendown()
while i!=7:
    t.forward(length)
    t.left(51.4)
    i+=1

