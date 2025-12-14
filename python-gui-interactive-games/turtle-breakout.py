import turtle
import time
import random

screen = turtle.Screen()
screen.title("Breakout")
screen.bgcolor("black")
screen.setup(width=650, height=650)

bound = turtle.Turtle()
bound.color("orange")
bound.speed(0.5)
bound.penup()
bound.goto(-290,290)
bound.pendown()
bound.begin_fill()
for x in range(4):
  bound.forward(590)
  bound.right(90)
  bound.begin_fill()
bound.end_fill()
bound.ht()

paddle = turtle.Turtle()
paddle.speed(0)
paddle.shape("square")
paddle.color("aqua")
paddle.shapesize(stretch_wid=1, stretch_len=5)
paddle.penup()
paddle.goto(0, -250)

ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = random.randint(-2 , 2)
ball.dy = random.randint(-2 , 2)

bricks = []
colors = ["dark green", "red", "deep pink" , "yellow" , "teal"]
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(-230, 250 - i * 25)
    bricks.append(brick)
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(-140, 250 - i * 25)
    bricks.append(brick)
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(-50, 250 - i * 25)
    bricks.append(brick)
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(40, 250 - i * 25)
    bricks.append(brick)
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(130, 250 - i * 25)
    bricks.append(brick)
for i in range(5):
    i = i * 1.5
    brick = turtle.Turtle()
    brick.speed(0.5)
    brick.shapesize(stretch_wid=1, stretch_len=3)
    brick.shape("square")
    brick.color(random.choice(colors))
    brick.penup()
    brick.goto(220, 250 - i * 25)
    bricks.append(brick)

def paddle_left():
    x = paddle.xcor()
    x -= 20
    if x > -260:
        paddle.setx(x)

def paddle_right():
    x = paddle.xcor()
    x += 20
    if x < 260:
        paddle.setx(x)
    
screen.listen()
screen.onkeypress(paddle_left, "Left")
screen.onkeypress(paddle_right, "Right")

hits = 0
screen.tracer(0)
while True:
    screen.update()
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    if ball.xcor() > 290 or ball.xcor() < -290:
        ball.dx *= -1
    if ball.ycor() > 290:
        ball.dy *= -1
    if (ball.ycor() < -240 and ball.ycor() > -250) and (ball.xcor() < paddle.xcor() + 50 and ball.xcor() > paddle.xcor() - 50):
        ball.dy *= -1

    for brick in bricks:
        if (ball.distance(brick) < 20):
            hits = hits + 1
            brick.goto(1000, 1000)  
            ball.dy *= -1

    if ball.ycor() < -290:
        bound.penup()
        bound.goto(-200,0)
        bound.color("tomato")
        bound.write("GAME OVER!", font=("Jokerman",50,"normal"))
        time.sleep(2)
        turtle.bye()

    if hits == 30:
        bound.penup()
        bound.goto(-200,0)
        bound.color("forest green")
        bound.write("    YOU WIN!", font=("Algerian",50,"normal"))
        time.sleep(2)
        turtle.bye()
        
    time.sleep(0.01)
    if ball.dx > 0:
        ball.dx += 0.001
    else:
        ball.dx -= 0.001
    if ball.dy > 0:
        ball.dy += 0.001
    else:
        ball.dy -= 0.001