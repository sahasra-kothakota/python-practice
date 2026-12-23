import turtle

dan = turtle.Turtle()
screen = turtle.Screen()

def move_forwards():
    dan.forward(10)

def move_back():
    dan.back(10)

def turn_right():
    dan.right(10)

def turn_left():
    dan.left(10)
def clear_screen():
    dan.clear()
    dan.penup()
    dan.home()
    dan.pendown()

def lift():
    dan.penup()
def down():
    dan.pendown()

screen.listen()
screen.onkey(move_forwards, "Up")
screen.onkey(move_back, "Down")
screen.onkey(turn_right, "Right")
screen.onkey(turn_left, "Left")
screen.onkey(clear_screen, "BackSpace")
screen.onkey(lift,"Home")
screen.onkey(down,"End")
screen.exitonclick()