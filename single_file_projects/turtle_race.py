import turtle
import random
red = turtle.Turtle(shape="turtle")
red.color("red")
red.penup()
red.goto(-230,200)

orange = turtle.Turtle(shape="turtle")
orange.color("orange")
orange.penup()
orange.goto(-230,170)

yellow = turtle.Turtle(shape="turtle")
yellow.color("yellow")
yellow.penup()
yellow.goto(-230,140)

green = turtle.Turtle(shape="turtle")
green.color("green")
green.penup()
green.goto(-230,110)

blue = turtle.Turtle(shape="turtle")
blue.color("blue")
blue.penup()
blue.goto(-230,80)

purple = turtle.Turtle(shape="turtle")
purple.color("purple")
purple.penup()
purple.goto(-230,50)

speed = [1,2,3,4,5,6,7,8,9,10,0]

screen = turtle.Screen()
bet = screen.textinput("Make your bet!", "which turtle do YOU think is gonna win?\nred,orange,yellow,green,blue or purple?").lower()

is_race_on = True

while is_race_on:
    red.forward(random.randint(1, 10))
    orange.forward(random.randint(1, 10))
    yellow.forward(random.randint(1, 10))
    green.forward(random.randint(1, 10))
    blue.forward(random.randint(1, 10))
    purple.forward(random.randint(1, 10))


    if red.xcor() > 230:
        is_race_on = False
        if bet == "red":
            print("You were right! 🥳 RED WON!!")
        else:
            print("You lost the bet. RED WON. 😢\nBetter luck next time!")
            
    elif orange.xcor() > 230:
        is_race_on = False
        if bet == "orange":
            print("You were right! 🥳 ORANGE WON!!")
        else:
            print("You lost the bet. ORANGE WON. 😢\nBetter luck next time!")
            
    elif yellow.xcor() > 230:
        is_race_on = False
        if bet == "yellow":
            print("You were right! 🥳 YELLOW WON!!")
        else:
            print("You lost the bet. YELLOW WON. 😢\nBetter luck next time!")
            
    elif green.xcor() > 230:
        is_race_on = False
        if bet == "green":
            print("You were right! 🥳 GREEN WON!!")
        else:
            print("You lost the bet. GREEN WON. 😢\nBetter luck next time!")
            
    elif blue.xcor() > 230:
        is_race_on = False
        if bet == "blue":
            print("You were right! 🥳 BLUE WON!!")
        else:
            print("You lost the bet. BLUE WON. 😢\nBetter luck next time!")
            
    elif purple.xcor() > 230:
        is_race_on = False
        if bet == "purple":
            print("You were right! 🥳 PURPLE WON!!")
        else:
            print("You lost the bet. PURPLE WON. 😢\nBetter luck next time!")



screen.exitonclick()