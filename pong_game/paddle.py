from turtle import Turtle


class Paddle(Turtle):

    def __init__(self, x, y,color):
        super().__init__()
        self.x = x
        self.y = y
        self.shape("square")
        self.color(color)
        self.penup()
        self.setheading(90)
        self.shapesize(1,5)
        self.speed("fastest")
        self.goto(x,y)

    def up(self):
            self.forward(45)
    
    def down(self):
            self.back(45)