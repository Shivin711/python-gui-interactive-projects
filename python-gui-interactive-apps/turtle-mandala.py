import turtle
import time
import random

def animation():
    turtle.clearscreen()
    colors = ["red","tomato","dark red","orange","dark orange","gold","goldenrod","yellow","lime","green","forest green","aqua","blue","medium blue","white"]

    Bob = turtle.Turtle()
    Ben = turtle.Turtle()
    Sam = turtle.Turtle()
    Jim = turtle.Turtle()
    window = turtle.Screen()

    turtle.bgcolor ("black")

    Bob.speed(0)
    Bob.pencolor(random.choice(colors))
    def bob(size, num):
        for i in range(num):
            Bob.fd(size)
            Bob.rt(360/num)

    for i in range(120):
        bob(200, 3)
        Bob.rt(3)

    Ben.speed(0)
    Ben.pencolor(random.choice(colors))
    def ben(size, num):
        for i in range(num):
            Ben.fd(size)
            Ben.rt(360/num)

    for i in range(12):
        ben(35, 20)
        Ben.rt(30)

    Sam.speed(0)
    Sam.pencolor(random.choice(colors))
    def sam(size, num):
        for i in range(num):
            Sam.fd(size)
            Sam.rt(360/num)

    for i in range(34):
        sam(50, 8)
        Sam.rt(12)

    Jim.speed(0)
    Jim.pencolor(random.choice(colors))
    def jim(size, num):
        for i in range(num):
            Jim.fd(size)
            Jim.rt(360/num)
                        
    for i in range(20):
        jim(150, 5)
        Jim.rt(20)
        
    time.sleep(5)
    animation()

animation()