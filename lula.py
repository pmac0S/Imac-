import turtle

tela = turtle.Screen()
tela.title("FAZ O L")
tela.bgcolor("black")
tela.setup(width=900, height=800)

caneta = turtle.Turtle()
caneta.speed(5)
caneta.pensize(3)
caneta.color("red")
caneta.fillcolor("red")

# Desenha uma estrela grande e preenchida
caneta.penup()
caneta.goto(0, 300)
caneta.setheading(-72)
caneta.pendown()

caneta.begin_fill()

for i in range(5):
    caneta.forward(300)
    caneta.right(144)

caneta.end_fill()

# Escreve a legenda
caneta.penup()
caneta.goto(0, -300)
caneta.color("red")
caneta.write(
    "FAZ O L",
    align="center",
    font=("Arial", 36, "bold")
)

caneta.hideturtle()

turtle.done()

