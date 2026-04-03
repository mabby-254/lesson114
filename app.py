import turtle

# Create screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # Background color

# Create turtle
pen = turtle.Turtle()
pen.pensize(4)
pen.speed(3)

# Function to draw a square
def draw_square(color):
    pen.color(color)
    for i in range(4):
        pen.forward(100)
        pen.right(90)

# Draw multiple squares with different colors
colors = ["red", "green", "blue", "purple"]

for c in colors:
    draw_square(c)
    pen.right(20)  # Turn a little for a cool design

# Hide turtle and finish
pen.hideturtle()
turtle.done()