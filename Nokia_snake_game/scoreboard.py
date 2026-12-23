from turtle import Turtle

ALIGN = "center"
FONT = ("Bradley Hand ITC", 24, "bold")
FONT_GAME_OVER = ("Bradley Hand ITC", 48, "bold")
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as data:
            self.high_score = int(data.read())
        self.color("gold")
        self.penup()
        self.goto(0, 265)
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.goto(0,265)
        self.color("gold")
        self.write(f"Score: {self.score}  High Score: {self.high_score}", align=ALIGN, font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.color("red")
        self.write(f"GAME OVER", align=ALIGN, font=FONT_GAME_OVER)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_score()

    def decrease_score(self):
        self.score -= 1
        self.clear()
        self.update_score()

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", "w") as data:
                data.write(f"{self.high_score}")
        self.score = 0
        self.clear()
        self.update_score()

    def increase_gold_score(self):
        self.score += 3
        self.clear()
        self.update_score()