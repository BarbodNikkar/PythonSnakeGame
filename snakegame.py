# Snake Game In Python
# By BarbodNikkar

import turtle
import time
import random

delay = 0.1

# Score
score = 0
high_score = 0

# Screen/Window
wn = turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.setworldcoordinates(-300, -300, 300, 300)
wn.tracer(0) # Turns The Screen Updates Off

# Snake Head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0,0)
head.direction = "stop"

# Snake Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = []

# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Score: 0 | High Score: 0", align="center", font=("Arial", 24, "bold"))

# Functions
def go_up():
    if head.direction != "down" :
        head.direction = "up"

def go_down():
    if head.direction != "up" :
        head.direction = "down"

def go_left():
    if head.direction != "right" :
        head.direction = "left"

def go_right():
    if head.direction != "left" :
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# KeyBoard Bindings
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

# Main Game Loop
while True:
    wn.update()

    # Check If The Head Touches The Border
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290 :
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        # Hide The Segments
        for segment in segments:
            segment.goto(1000,1000)

        # Clear The Segments List
        segments.clear()

        # Reset Score
        score = 0

        # Reset The Delay
        delay = 0.1

        # Update The Score Display
        pen.clear()
        pen.write("Score: {} | High Score: {}".format(score, high_score), align="center", font=("Arial", 24, "bold"))
        
    # Check If The Snake Touches The Food
    if head.distance(food) < 20 :

        # Move The Food To A Random Place
        x = random.randint(-13, 13) * 20
        y = random.randint(-13, 13) * 20

        food.goto(x, y)

        # Add A Segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("light green")
        new_segment.penup()
        segments.append(new_segment)

        # Shorten The Delay
        delay -= 0.003

        # Increase The Score
        score += 10

        if score > high_score:
            high_score = score

        pen.clear()
        pen.write("Score: {} | High Score: {}".format(score, high_score), align="center", font=("Arial", 24, "bold"))

    # Move The End Segments First In Reverse Order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # Move Segment 0 To Where The Head Is
    if len(segments) > 0 :
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Check If The Head Touches The Body
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(0.4)
            head.goto(0,0)
            head.direction = "stop"

            # Hide The Segments
            for segment in segments:
                segment.goto(1000,1000)

            # Clear The Segments List
            segments.clear()

            # Reset Score
            score = 0

            # Reset The Delay
            delay = 0.1

            # Update The Score Display
            pen.clear()
            pen.write("Score: {} | High Score: {}".format(score, high_score), align="center", font=("Arial", 24, "bold"))

    time.sleep(delay)

wn.mainloop()
