from turtle import Turtle, Screen

# Setup Screen
s = Screen()
s.setup(width=700, height=500)
s.bgcolor('beige')
s.title('Digital Signature Pad')

# Create a turtle object
t = Turtle()
t.speed('fast')

# Move turtle where mouse is dragged
def draw(x, y):
    """Draw on screen when mouse is dragged."""
    t.ondrag(None)
    t.setheading(t.towards(x, y))
    t.goto(x, y)
    t.ondrag(draw)

# Clear screen when 'c' is pressed
def clr_scr():
    """Clear the Screen."""
    t.clear()

# Hide turtle when 'h' is pressed
def hide_tur():
    """Hide the turtle."""
    t.hideturtle()

# Show turtle when 's' is pressed
def show_tur():
    """Show the turtle."""
    t.showturtle()

s.onscreenclick(draw)

s.listen()
s.onkey(clr_scr, 'c')
s.onkey(hide_tur, 'h')
s.onkey(show_tur, 's')

s.mainloop()
