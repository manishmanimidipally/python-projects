from turtle import Turtle,Screen

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=5,stretch_len=1)
        self.color("white")
        self.penup()
        self.goto(position)

    def move_up(self):
        if self.ycor()<240:
            new_y = self.ycor()+30
            self.sety(new_y)
        
    def move_down(self):
        if self.ycor()>-240:
            new_y=self.ycor()-30
            self.sety(new_y)