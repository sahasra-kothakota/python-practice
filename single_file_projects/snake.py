import turtle
import time
screen = turtle.Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("SNAKE GAME")
screen.tracer(0)

segments = []

segment_1 = turtle.Turtle(shape = "square")
segment_1.color("white")
segment_1.penup()
segments.append(segment_1)

segment_2 = turtle.Turtle(shape = "square")
segment_2.color("white")
segment_2.penup()
segment_2.goto(-20,0)
segments.append(segment_2)

segment_3 = turtle.Turtle(shape = "square")
segment_3.color("white")
segment_3.penup()
segment_3.goto(-40,0)
segments.append(segment_3)

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    for seg_num in range(len(segments) - 1, 0, -1):
        new_x = segments[seg_num -1].xcor()
        new_y = segments[seg_num -1].ycor()
        segments[seg_num].goto(new_x, new_y)
    segment_1.forward(20)







screen.exitonclick()