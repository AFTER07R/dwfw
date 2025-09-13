from turtle import *

# Background and pen settings
bgcolor("black")
pencolor("white")
fillcolor("red")
pensize(5)

# Function to draw a heart
def heart(f, c):
    begin_fill()
    lt(40)
    fd(f)
    circle(c, 210)
    rt(138)
    circle(c, 210)
    fd(f)
    end_fill()

# Draw first heart
penup()
goto(-50, -70)
pendown()
heart(140, 70)

# Draw second heart
penup()
goto(70, 70)
pendown()
heart(140, 70)

done()