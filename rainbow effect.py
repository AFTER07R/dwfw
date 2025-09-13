from turtle import *
from colorsys import hsv_to_rgb

setposition(50, -50)
speed(0)
bgcolor('black')
pensize(2)

h = 0

for i in range(120):
    for j in range(4):
        color(hsv_to_rgb(h, 1, 1))   # HSV to RGB for rainbow effect
        h += 0.003
        circle(40 + i*5, 90)         # draw arc
        forward(250)                 # move forward
        left(90)                     # turn left
    rt(10)                           # rotate right

hideturtle()
done()


