import turtle

drawing_board = turtle.Screen()

drawing_board.bgcolor(str(input("Lütfen tahtanın rengini belirlemek için ingilizce bir renk giriniz : ")))
drawing_board.title("Python Turtle")


turtle_instance = turtle.Turtle()
colour = str(input("Lütfen kalemin rengini ingilizce bir şekilde giriniz : "))
turtle_instance.color(colour)
size = float(input("Lütfen kalemin boyutunu giriniz : "))
turtle_instance.pensize(size)
speed = turtle_instance.speed(0)
forward = int(input("Lütfen kaleminizin kaç piksel boyunca ilerlemisini istediğinizi giriniz : "))
turn = int(input("Lütfen kalemizin kaç derece dönmesini istediğinizi giriniz : "))
'''
def turtle_pen_up():
    turtle_instance.penup()
def turtle_pen_down():
    turtle_instance.pendown()
'''
def clean():
    turtle_instance.clear()
def move():
    turtle_instance.forward(forward)
def moveback():
    turtle_instance.backward(forward)
def turnleft():
    #turtle_instance.setheading(turtle_instance.heading()-10)
    turtle_instance.left(turn)
def turnright():
    #turtle_instance.setheading(turtle_instance.heading()+10)
    turtle_instance.right(turn)
def eraser():
    turtle_instance.reset()
    turtle_instance.color(colour)
    turtle_instance.pensize(size)

turtle.listen() # girişleri dinlemesini sağlar
turtle.onkey(clean,"C".lower())
turtle.onkeypress(move,"W".lower())
turtle.onkeypress(moveback, "S".lower())
turtle.onkeypress(turnright,"D".lower())
turtle.onkeypress(turnleft,"A".lower())
turtle.onkey(eraser,"E".lower())

drawing_board.mainloop()

