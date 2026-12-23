from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.direction = [35, 45, 50, 139, 130, 145, 210, 220, 230, 330, 350, 345]
        self.shape("circle")
        self.color("white")
        self.penup()
        self.setheading(random.choice(self.direction))

    def move(self):
        self.forward(15)

    def reset(self):
        self.goto(0, 0)
        self.setheading(random.choice(self.direction))