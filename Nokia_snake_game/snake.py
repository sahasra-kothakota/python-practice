#‼️‼️PLAY HERE🎮‼️‼️ 
import turtle 
import time 
import random 
from Class_D20 import Snake 
from food import Food 
from scoreboard import Scoreboard 
from minus import Minus 
from gold import Gold 

screen = turtle.Screen() 
screen.setup(600,600) 
screen.bgcolor("black") 
screen.title("SNAKE GAME to make the high score count you must hit the 'C' key") 
screen.tracer(0) 

# Initialize game objects globally so all functions can see them
snake = Snake() 
food = Food() 
minus = Minus() 
score = Scoreboard() 
trophy = None # Start as None so the game loop doesn't crash if chance isn't 5

number = 0 
gold_chance = random.randint(1, 5) 
if gold_chance == 2: 
    trophy = Gold() 

def restart_game(): 
    global game_is_on, number, gold_chance, trophy
    if not game_is_on: 
        score.reset() 
        snake.reset() 
        food.refresh() 
        minus.minus_refresh() 
        
        # Roll for a new trophy on restart
        gold_chance = random.randint(1, 5) 
        if gold_chance == 2: 
            if trophy is None: 
                trophy = Gold() 
            else: 
                trophy.gold_refresh() 
        elif trophy is not None: 
            trophy.hideturtle() 
            
        game_is_on = True 
        run_game_loop() 
        number = 0 

screen.listen() 
screen.onkey(snake.up, "Up") 
screen.onkey(snake.down, "Down") 
screen.onkey(snake.right, "Right") 
screen.onkey(snake.left, "Left") 
screen.onkey(restart_game, "c") 

game_is_on = True 

def run_game_loop(): 
    # Added gold_chance and trophy here so they can be changed inside the loop
    global game_is_on, number, gold_chance, trophy 
    
    while game_is_on: 
        screen.update() 
        time.sleep(0.1) 
        snake.move() 
        
        # Eat normal food
        if snake.head.distance(food) < 18: 
            food.refresh() 
            minus.minus_refresh() 
            snake.extend() 
            score.increase_score() 
            number += 1 
            
            # FIXED: Kept this inside the food block so it only rolls when you eat food
            if gold_chance != 2: 
                gold_chance = random.randint(1, 5) 
                if gold_chance == 2: 
                    if trophy is None: 
                        trophy = Gold() 
                    else: 
                        trophy.gold_refresh() 

        # Hit minus item
        if snake.head.distance(minus) < 18: 
            food.refresh() 
            minus.minus_refresh() 
            if gold_chance == 2 and trophy is not None: 
                trophy.gold_refresh() 
            snake.remove() 
            score.decrease_score() 
            number -= 1 
            
            # FIXED: Reset gold chance when you hit a hazard so a trophy clears out safely
            if trophy is not None:
                trophy.hideturtle()
            gold_chance = random.randint(1, 5)

        # Wall collisions
        if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290: 
            game_is_on = False 
            score.game_over() 
            
        # Tail collisions
        for segment in snake.segments[1:]: 
            if snake.head.distance(segment) < 10: 
                game_is_on = False 
                score.game_over() 
                
        # Too many penalties loss condition
        if number == -2: 
            game_is_on = False 
            score.game_over() 
            
        # Collect Gold Trophy
        if gold_chance == 2 and trophy is not None: 
            trophy.showturtle() 
            if snake.head.distance(trophy) < 18: 
                trophy.hideturtle() 
                snake.extend() 
                snake.extend() 
                snake.extend() 
                score.increase_gold_score() 
                number += 3 
                gold_chance = 0 

# Kick off the game for the first time 
run_game_loop() 
screen.exitonclick()