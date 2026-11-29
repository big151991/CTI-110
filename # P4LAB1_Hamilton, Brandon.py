# P4LAB1_LastnameFirstname
# CTI-110
#
# Pseudocode:
# 1. Import the turtle library.
# 2. Create a screen and change the background color.
# 3. Create a turtle and change its color.
# 4. Draw a square using a while loop.
# 5. Move the turtle to the top of the square.
# 6. Draw a triangle using a for loop.
# 7. Keep the window open until clicked.

import turtle

# Set up screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

# Create turtle
house = turtle.Turtle()
house.color("brown")
house.pensize(3)
house.speed(3)

# Draw square (house body) using WHILE loop
count = 0
while count < 4:
    house.forward(100)
    house.left(90)
    count += 1

# Move to top-left corner of square
house.penup()
house.goto(0, 100)
house.pendown()

# Draw triangle (roof) using FOR loop
for side in range(3):
    house.forward(100)
    house.left(120)

# Keep window open
screen.exitonclick()
