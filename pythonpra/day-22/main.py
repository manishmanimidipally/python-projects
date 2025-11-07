from turtle import Turtle,Screen 
from paddle import Paddle
from ball import Ball
import time
from score import Score
screen = Screen()
screen.tracer(0)
screen.setup(width=800,height=600)
screen.bgcolor("black")


paddle_r=Paddle((350,0))
paddle_l=Paddle((-350,0))
ball = Ball()
score=Score()
screen.listen()
screen.onkey(paddle_r.move_up,"Up")
screen.onkey(paddle_r.move_down,"Down")
screen.onkey(paddle_l.move_up,"w")
screen.onkey(paddle_l.move_down,"s")

game_on =True
while game_on:
    screen.update()
    time.sleep(0.06)
    ball.move()

    if ball.ycor()>280 or ball.ycor()<-280:
        ball.bounce_y()

    if ball.distance(paddle_r)<50 and ball.xcor()>320  or ball.distance(paddle_l)<50 and ball.xcor()<-320:
        ball.bounce_x()
    
    if ball.xcor() > 380:
        ball.reset_position()
        score.l_point()

    if ball.xcor()<  - 380:
        ball.reset_position()
        score.r_point()
        
    
    
    

screen.exitonclick()