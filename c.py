from turtle import *

# Setup
setposition(-60, 0)
speed(0)
bgcolor('black')
colors = ['orange', 'white']
pensize(2)

# Pattern
for i in range(150):
    color(colors[i % 2])   # alternate orange and white
    rt(i)
    circle(90, i)
    up()
    fd(i * 1.5)
    down()
    rt(90)
    fd(i - 65)

done()