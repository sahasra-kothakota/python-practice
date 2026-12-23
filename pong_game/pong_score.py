from turtle import Turtle

ALIGN = "center"
FONT = ("Bradley Hand ITC", 24, "bold")
FONT_GAME_OVER = ("Bradley Hand ITC", 48, "bold")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.player_1_score = 0
        self.player_2_score = 0
        self.penup()
        self.hideturtle()
        self.draw_scoreboard()

        


    def draw_scoreboard(self):
        self.clear()

        self.goto(-170, 265)
        self.color("red")
        self.write(f"RED: {self.player_1_score}", align=ALIGN, font=FONT)

        self.goto(170, 265)
        self.color("blue")
        self.write(f"BLUE: {self.player_2_score}", align=ALIGN, font=FONT)

    def increase_score_red(self):
        self.player_1_score += 1
        self.clear()
        self.draw_scoreboard()

    def increase_score_blue(self):
        self.player_2_score += 1
        self.clear()
        self.draw_scoreboard()

    def red_win(self):
        self.color("red")
        self.goto(0,0)
        self.write(f"RED WINS!", align=ALIGN, font=FONT_GAME_OVER)

    def blue_win(self):
        self.color("blue")
        self.goto(0,0)
        self.write(f"BLUE WINS!", align=ALIGN, font=FONT_GAME_OVER)