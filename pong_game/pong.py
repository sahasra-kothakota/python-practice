import turtle
import time
from paddle import Paddle
from ball import Ball
from pong_score import Scoreboard

screen= turtle.Screen()
screen.setup(800,600)
screen.bgcolor("black")
screen.title("PONG ARCADE GAME")
screen.listen()
screen.tracer(0)

player_1_score = 0
player_2_score = 0

player_2 = Paddle(350,0,"blue")
player_1 = Paddle(-350,0,"red")
ball = Ball()
score = Scoreboard()
net = turtle.Turtle()
net.pencolor("white")
net.hideturtle()
net.speed(0)
net.penup()
net.goto(0,280)
net.pensize(2)
net.right(90)
net.pendown()
for line in range(40):
    net.forward(5)
    net.penup()
    net.forward(10)
    net.pendown()
    screen.update()

screen.onkey(player_2.up, "Up")
screen.onkey(player_2.down, "Down")
screen.onkey(player_1.up, "w")
screen.onkey(player_1.down, "s")


game_is_on = True
while game_is_on == True:
    screen.update()
    time.sleep(0.07)
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.setheading(360 - ball.heading())


    if ball.distance(player_2) < 50 and ball.xcor() > 320:
        ball.setheading(180 - ball.heading())

    elif ball.distance(player_1) < 50 and ball.xcor() < -320:
        ball.setheading(180 - ball.heading())

    if ball.xcor() > 380:
        ball.reset()
        screen.update()
        time.sleep(0.5)
        score.increase_score_red()

    elif ball.xcor() < -380:
        ball.reset()
        screen.update()
        time.sleep(0.5)
        score.increase_score_blue()

    if score.player_1_score == 11:
        score.red_win()
        game_is_on = False
    elif score.player_2_score == 11:
        score.blue_win()
        game_is_on = False



screen.exitonclick()