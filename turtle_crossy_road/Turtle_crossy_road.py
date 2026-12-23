import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard


screen = Screen()
screen.setup(600, 600)
screen.bgcolor("grey")
screen.title("TURTLE CROSSY ROAD")
screen.tracer(0)
screen.listen()
fake_dan = Player()
car = CarManager()
score = Scoreboard()

screen.onkey(fake_dan.move_up, "Up")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car.create_car()
    car.move_cars()
    for cars in car.all_cars:
        if cars.distance(fake_dan) < 25:
            game_is_on = False
            score.game_over()

    if fake_dan.ycor() > 280:
        fake_dan.goto(0,-280)
        car.level_up()
        score.update_score()

screen.exitonclick()