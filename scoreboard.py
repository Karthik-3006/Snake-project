from turtle import Turtle, Screen
class creating_score(Turtle):
    def __init__(self, score, highscore):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("red")
        self.goto(-130, 250)
        self.clear()
        self.write(f"Score: {score} / High Score: {highscore}", font=("Arial", 18, "bold"))