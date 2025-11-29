import turtle
t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("black")

t.speed("fastest")
t.hideturtle()

colors = ["blue","red","green","yellow","pink","orange"]

for x in range (200):
    t.pencolor(colors[x % len(colors)])
    t.width(2)
    t.forward(x*2)
    t.left(59)

turtle.done()