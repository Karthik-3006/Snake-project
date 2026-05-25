from turtle import Turtle, Screen
screen = Screen()
class snake_body():
    def __init__(self):
        self.snake_list2 =[]
        self.pos = [(0,0), (-20,0), (-40,0)]
    def snakes(self):
        for i in range(3):
            body = Turtle()
            body.penup()
            body.color("white")
            body.shape("circle")
            self.snake_list2.append(body)
    def backing(self):
        k = 0
        for i in self.snake_list2:
            i.goto(self.pos[k])
            k += 1
            i.setheading(0)
            screen.tracer(0)
            screen.update()
    
    def moving(self):
        for i in range(len(self.snake_list2)-1, 0, -1):
            self.snake_list2[i].goto(self.snake_list2[i-1].xcor(), self.snake_list2[i-1].ycor())
            self.snake_list2[i].showturtle()
        self.snake_list2[0].fd(20)
    
    def border_touch(self):
        if self.snake_list2[0].xcor() >= 300 or self.snake_list2[0].xcor() <= -300 or self.snake_list2[0].ycor() >= 300 or self.snake_list2[0].ycor() <= -300:
            for i in range(len(self.snake_list2)):
                self.snake_list2[i].hideturtle()
            self.snake_list2.clear()
            self.snakes()
            self.backing()
            return True
    
    def up(self):
        if self.snake_list2[0].heading() != 270:
            self.snake_list2[0].setheading(90)
    def down(self):
        if self.snake_list2[0].heading() != 90:
            self.snake_list2[0].setheading(270)
    def left(self):
        if self.snake_list2[0].heading() != 0:
            self.snake_list2[0].setheading(180)
    def right(self):
        if self.snake_list2[0].heading() != 180:
            self.snake_list2[0].setheading(0)