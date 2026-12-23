import turtle
import random
turtle.colormode(255)


#rgb_colours = []
#extracted_colors = colorgram.extract('hirst.jpg', 30)
#for color in extracted_colors:
#    r = color.rgb.r
#    g = color.rgb.g
#    b = color.rgb.b
#   new_color = (r,g,b)
#    rgb_colours.append(new_color)
#print(rgb_colours)
dan = turtle.Turtle()

colour_list = [(133, 164, 202), (225, 150, 101), (30, 43, 64), (201, 136, 148), (163, 59, 49), (236, 212, 88), (44, 101, 147), (136, 181, 161), (148, 64, 72), (51, 41, 45), (161, 32, 29), (60, 115, 99), (59, 48, 45), (170, 29, 32), (215, 83, 73), (236, 167, 157), (230, 163, 168), (36, 61, 55), (15, 96, 71), (33, 60, 106), (172, 188, 219), (194, 99, 108), (106, 126, 158), (18, 83, 105), (175, 200, 188), (35, 150, 209)]

dan.setheading(220)
for _ in range(7):
    dan.penup()
    dan.forward(50)

dan.forward(25)
dan.left(140)

def draw():
    for _ in range(12):
        dan.dot(20,random.choice(colour_list))
        dan.forward(50)
draw()

def repeat_from_right():
    dan.left(145)
    dan.forward(75)
    dan.left(35)
    dan.back(10)

def repeat_from_left():
    dan.right(145)
    dan.forward(75)
    dan.right(35)
    dan.back(10)

for _ in range(5):
    repeat_from_right()
    draw()
    repeat_from_left()
    draw()

repeat_from_right()
draw()



screen = turtle.Screen()
screen.exitonclick()