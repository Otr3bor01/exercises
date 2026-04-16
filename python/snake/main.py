import turtle

def displayMenu():
    print("Snake 0.0.1")
    print("To do: input, graphic")

def setBorders():
    segno = turtle.Turtle() #crea un oggetto di classe Turtle chiamato segno
    segno.hideturtle()
    segno.speed(0)
    segno.color("#C87DD4")
    segno.pensize(3)

    segno.penup() #alza la "penna"
    segno.goto(-299, -299)
    segno.pendown() #abbassa la "penna"

    for j in range(4):
        segno.forward(598)
        segno.left(90)

    #schermo
    

    schermo = turtle.Screen()
    schermo.tracer(0,0)
    schermo.setup(600,600)
    schermo.bgcolor("#C8C8C8")


def main():
    displayMenu()
    setBorders()
    input()
main()