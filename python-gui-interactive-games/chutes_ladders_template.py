import turtle
import random

screen = turtle.Screen()
screen.title("Snakes and Ladders!")
screen.bgcolor("black")

x = -300
y = -315

# Board Creation Number 1
for i in range(50):
    board = turtle.Turtle()
    board.speed(0)
    board.pu()
    board.shape("square")
    board.shapesize(3, 3)
    
    if i % 2 == 0:
        board.color("pink")
    if i % 2 == 1:
        board.color("aqua")
    if i == 40:
        board.color("tomato")
    
    x += 60
    if i % 10 == 0:
        y += 120
        x = -300
    
    board.goto(x,y)

x = -300
y = -375

# Board Creation Number 2
for i in range(50):
    board = turtle.Turtle()
    board.speed(0)
    board.pu()
    board.shape("square")
    board.shapesize(3, 3)
    
    if i % 2 == 0:
        board.color("aqua")
    if i % 2 == 1:
        board.color("pink")
    if i == 0:
        board.color("forest green")

    x += 60
    if i % 10 == 0:
        y += 120
        x = -300
    
    board.goto(x,y)

x = -300
y = -300
write = turtle.Turtle()
write.speed(0)
write.pu()
write.goto(x,y)

# Writing the numbers
for i in range(101):
    write.pd()
    write.write(i,20)
    
    if 0 < i < 10 or 20 < i < 30 or 40 < i < 50 or 60 < i < 70 or 80 < i < 90:
        x += 60
    elif 10 < i < 20 or 30 < i < 40 or 50 < i < 60 or 70 < i < 80 or 90 < i < 100:
        x -= 60

    if i % 10 == 0:
        y += 60

    write.pu()
    write.goto(x,y)

write.color("white")
write.pu()
write.goto(-308 , -260)
write.pd()
write.write("Start",25)
write.pu()
write.goto(-308 , 280)
write.pd()
write.write("Home",25)
write.ht()

# Ladder 2-23

ladder = turtle.Turtle()
ladder.speed(0)
ladder.pensize(5)
ladder.color("orange")

ladder.penup()
ladder.goto(-250, -260)  
ladder.pendown()
ladder.goto(-190, -140)   
ladder.penup()
ladder.goto(-230, -260)   
ladder.pendown()
ladder.goto(-170, -140)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -260
    end_y = -140
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 9:
            continue
        else:
            y = start_y + i * step
            ladder.goto(-250 + 6.5 * i, y)
            ladder.pendown()
            ladder.goto(-230 + 6.5 * i, y)
            ladder.penup()

draw_rungs(10)

# Ladder 32-51

ladder.color("goldenrod")
ladder.penup()
ladder.goto(170, -80)  
ladder.pendown()
ladder.goto(230, 40)   
ladder.penup()
ladder.goto(190, -80)   
ladder.pendown()
ladder.goto(250, 40)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -90
    end_y = 30
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 9:
            continue
        else:
            y = start_y + ((1.1 * i) * step)
            ladder.goto(160 + 8.25 * i, y)
            ladder.pendown()
            ladder.goto(180 + 8.25 * i, y)
            ladder.penup()

draw_rungs(10)

# Ladder 75-96

ladder.color("goldenrod")
ladder.penup()
ladder.goto(0, 160)  
ladder.pendown()
ladder.goto(-60, 280)   
ladder.penup()
ladder.goto(20, 160)   
ladder.pendown()
ladder.goto(-40, 280)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = 160
    end_y = 280
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 9:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(0 - 7.5 * i, y - 5)
            ladder.pendown()
            ladder.goto(20 - 7.5 * i, y - 5)
            ladder.penup()

draw_rungs(10)

# Ladder 70-89

ladder.color("orange")
ladder.penup()
ladder.goto(230, 100)  
ladder.pendown()
ladder.goto(170, 220)   
ladder.penup()
ladder.goto(250, 100)   
ladder.pendown()
ladder.goto(190, 220)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = 100
    end_y = 220
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 9:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(230 - 7.25 * i, y - 5)
            ladder.pendown()
            ladder.goto(250 - 7.25 * i, y - 5)
            ladder.penup()

draw_rungs(10)

# Ladder 62-78

ladder.color("orange")
ladder.penup()
ladder.goto(-250, 100)  
ladder.pendown()
ladder.goto(-190, 160)   
ladder.penup()
ladder.goto(-230, 100)   
ladder.pendown()
ladder.goto(-170, 160)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = 100
    end_y = 160
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 5:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(-250 + 11 * i, y - 5)
            ladder.pendown()
            ladder.goto(-230 + 11 * i, y - 5)
            ladder.penup()

draw_rungs(6)

# Ladder 8-12

ladder.color("goldenrod")
ladder.penup()
ladder.goto(110, -260)  
ladder.pendown()
ladder.goto(170, -200)   
ladder.penup()
ladder.goto(130, -260)   
ladder.pendown()
ladder.goto(190, -200)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -260
    end_y = -200
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i == 5:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(110 + 11 * i, y - 5)
            ladder.pendown()
            ladder.goto(130 + 11 * i, y - 5)
            ladder.penup()

draw_rungs(6)

# Ladder 39-80

ladder.color("goldenrod")
ladder.penup()
ladder.goto(-250, -90)  
ladder.pendown()
ladder.goto(-310, 150)   
ladder.penup()
ladder.goto(-230, -90)   
ladder.pendown()
ladder.goto(-290, 150)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -90
    end_y = 150
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i > 11:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(-250 - 5 * i, y - 5)
            ladder.pendown()
            ladder.goto(-230 - 5 * i, y - 5)
            ladder.penup()

draw_rungs(14)

# Ladder 29-54

ladder.color("orange")
ladder.penup()
ladder.goto(170, -140)  
ladder.pendown()
ladder.goto(50, 40)   
ladder.penup()
ladder.goto(190, -140)   
ladder.pendown()
ladder.goto(70, 40)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -140
    end_y = 40
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i > 11:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(170 - 10 * i, y - 5)
            ladder.pendown()
            ladder.goto(190 - 10 * i, y - 5)
            ladder.penup()

draw_rungs(14)

# Ladder 17-93

ladder.color("goldenrod")
ladder.penup()
ladder.goto(-130, -200)  
ladder.pendown()
ladder.goto(110, 280)   
ladder.penup()
ladder.goto(-110, -200)   
ladder.pendown()
ladder.goto(130, 280)    

def draw_rungs(number_of_rungs):
    ladder.penup()
    start_y = -200
    end_y = 280
    step = (end_y - start_y) / (number_of_rungs - 1)
    for i in range(number_of_rungs):
        if i == 0 or i > 26:
            continue
        else:
            y = start_y + (1.1 * i) * step
            ladder.goto(-130 + 9 * i, y - 5)
            ladder.pendown()
            ladder.goto(-110 + 9 * i, y - 5)
            ladder.penup()

draw_rungs(30)
ladder.ht()

player = turtle.Turtle()
player.speed(1)
player.shape("square")
player.color("blue")
player.pu()
player.goto(-320 , -270)

cpu = turtle.Turtle()
cpu.speed(1)
cpu.shape("square")
cpu.color("red")
cpu.pu()
cpu.goto(-290 , -270)

one = turtle.Turtle()
one.shape("square")
one.color("red")
one.pu()
one.goto(325 , 0)

two = turtle.Turtle()
two.shape("square")
two.color("orange")
two.pu()
two.goto(350 , 0)

three = turtle.Turtle()
three.shape("square")
three.color("yellow")
three.pu()
three.goto(375 , 0)

four = turtle.Turtle()
four.shape("square")
four.color("lime")
four.pu()
four.goto(400 , 0)

five = turtle.Turtle()
five.shape("square")
five.color("forest green")
five.pu()
five.goto(425 , 0)

six = turtle.Turtle()
six.shape("square")
six.color("green")
six.pu()
six.goto(450 , 0)

write2 = turtle.Turtle()
write2.color("black")
write2.ht()
write2.pu()
x = 325

for i in range(6):
    write2.goto(x , -7)
    x += 25
    write2.write(i + 1, 15)

arrow = turtle.Turtle()
arrow.speed(0)
arrow.shape("triangle")
arrow.rt(90)
arrow.color("white")
arrow.pu()
arrow.goto(325 , 25)
arrow.speed(0.15)

spin = random.randint(30 , 50)

def up_click(x , y):
    global direc
    global speed

    direc = ""
    speed = 0.15
    while True:
        if 325 <= x <= 425 and 100 <= y <= 140:
            x = arrow.xcor()
            move = 0
            find = 0
            while find < 6:
                find += 1
            while move != spin:
                x = arrow.xcor()
                if x == 450:
                    direc = "Left"
                    arrow.goto(x - 25 , 25)
                    move += 1
                elif x == 325:
                    direc = "Right"
                    arrow.goto(x + 25 , 25)
                    move += 1
                else:
                    if direc == "Left":
                        arrow.goto(x - 25 , 25)
                        move += 1
                    elif direc == "Right":
                        arrow.goto(x + 25 , 25)
                        move += 1
                speed = speed + 0.5
                arrow.speed(speed)           
        else:
            continue

write.pu()
write.goto(350 , 200)
write.color("white")
write.write("Your Turn:" , font=("Times New Roman" , 35 , "bold"))
write.pu()
write.goto(300 , 100)
write.write("If it's your turn, press the up arrow to spin!" , font=("Times New Roman" , 15 , "normal"))

while True:
    screen.listen()
    screen.onkey(up_click, "Up")
    
    x = arrow.xcor()
    y = arrow.ycor()
    
    
    y = y + 60
    if arrow.distance(one) < 30:
        steps = 1
    elif arrow.distance(two) < 30:
        steps = 2
    elif arrow.distance(three) < 30:
        steps = 3
    elif arrow.distance(four) < 30:
        steps = 4
    elif arrow.distance(five) < 30:
        steps = 5
    elif arrow.distance(six) < 30:
        steps = 6

    x2 = player.xcor()
    y2 = player.ycor()
    player.fd(60 * steps)
    continue

