from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()

    def print_score(self):
        self.clear()
        self.goto(0, 270)
        self.penup()
        self.color("white")
        self.write(arg=f"Score: {self.score}", move = False, align="center", font=("Courier", 20, "normal"))

    def game_over(self):
        self.clear()
        self.goto(0, 0)
        self.write(arg=f"GAME OVER!", align="center", font=("Courier", 50, "normal"))
        self.goto(0, -50)
        self.write(arg=f"Final Score: {self.score}", align="center", font=("Courier", 50, "normal"))




