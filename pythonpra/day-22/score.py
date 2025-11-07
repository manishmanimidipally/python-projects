from turtle import Turtle 

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.paddle_l=0
        self.paddle_r=0
        self.updatescore()


    def updatescore(self):
        self.clear()
        self.goto(-100,200)
        self.write(self.paddle_l,align="center",font=("Arial",80,"normal"))
        self.goto(100,200)
        self.write(self.paddle_r,align="center",font=("Arial",80,"normal"))


    def l_point(self):
        self.paddle_l +=1
        self.updatescore()

    def r_point(self):
        self.paddle_r +=1
        self.updatescore()
        