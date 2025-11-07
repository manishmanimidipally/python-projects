from turtle import Turtle

class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.score=0
        with open("data1.txt","r") as data:
            self.high_score = int(data.read())
        self.color("white")
        self.penup()
        self.goto(0,267)
        self.update_scoreboard()
        self.hideturtle()
        
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score} HighScore :{self.high_score} ",align="center",font=("Arial",24,"normal"))


    def rescore(self):
        if self.score >  self.high_score:
            self.high_score=self.score
        self.score=0
        self.update_scoreboard()
        
    
    def increase_score(self):
        self.score += 1
        self.update_scoreboard()