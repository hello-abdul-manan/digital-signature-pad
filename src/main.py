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

s.onscreenclick(draw)
s.mainloop()
