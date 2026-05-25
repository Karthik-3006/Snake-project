from turtle import Turtle, Screen
from scoreboard import creating_score
from snake import snake_body
import time
import random
from new import creating_food
screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.tracer(0)
score = 0
colors = ["red", "green", "blue", "orange", "purple", "silver"]
with open("./Projects/python/snake_game/text.txt") as data:
    highscore = int(data.read())
new_highscore = 0
snake_bodies = snake_body()
snake_bodies.snakes()
snake_bodies.backing()
food = creating_food()
scoring = creating_score(score, highscore)
screen.listen()
screen.onkey(snake_bodies.up, "Up")
screen.onkey(snake_bodies.down, "Down")
screen.onkey(snake_bodies.left, "Left")
screen.onkey(snake_bodies.right, "Right")
condition = True
color = "white"
while condition:
    # color = random.choice(colors)
    
    
    if score < 10:
        time.sleep(0.1)
        screen.update()
    elif score < 30:
        time.sleep(0.08)
        screen.update()
    else:
        time.sleep(0.05)
        screen.update()
    
    randomx = random.randint(-280, 280)
    randomy = random.randint(-280, 280)
    snake_bodies.moving()
    if snake_bodies.border_touch():
        score = 0
        scoring.clear()
        scoring = creating_score(score, highscore)
    if snake_bodies.snake_list2[0].distance(food) < 15:
        new_turtle = Turtle("circle")
        new_turtle.penup()
        new_turtle.hideturtle()
        snake_bodies.snake_list2.append(new_turtle)
        for i in snake_bodies.snake_list2:
            i.color(color)
        color = random.choice(colors)
        score += 1
        if score >= highscore:
            highscore = score
            with open("./snake_game/text.txt", mode="w") as data:
                data.write(f"{highscore}")
        scoring.clear()
        scoring = creating_score(score, highscore)

        food.color(color)
        
        food.goto(randomx, randomy)
        
        
    
        
    for i in range(1, len(snake_bodies.snake_list2)):
        if snake_bodies.snake_list2[0].distance(snake_bodies.snake_list2[i]) < 15:
            condition = False

screen.exitonclick()