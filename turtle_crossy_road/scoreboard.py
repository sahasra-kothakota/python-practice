from turtle import Turtle

FONT = ("Bradley Hand ITC", 24, "bold")
FONT_GAME_OVER = ("Bradley Hand ITC", 48, "bold")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("gold")
        self.penup()
        self.goto(-290,260)
        self.hideturtle()
        self.write_score()

    def write_score(self):
        self.write(f"Score: {self.score}", align="left", font=FONT)

    def game_over(self):
        self.goto(5,-5)
        self.color("red3")
        self.write(f"GAME OVER", align="center", font=FONT_GAME_OVER)
        self.color("red")
        self.goto(0,0)
        self.write(f"GAME OVER", align="center", font=FONT_GAME_OVER)

    def update_score(self):
        self.score += 1
        self.clear()
        self.write_score()