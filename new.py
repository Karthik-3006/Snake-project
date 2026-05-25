from turtle import Turtle, Screen
import random
screen = Screen()

class creating_food(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(random.randint(-280, 280), random.randint(-280, 280))
        self.shape("circle")
        self.color("white")
        self.shapesize(0.5, 0.5)