import turtle

# setup layar
screen = turtle.Screen()
screen.bgcolor("white")

# buat turtle
t = turtle.Turtle()
t.speed(3)
t.penup()
t.goto(-150, 50)
t.pendown()

# fungsi untuk menggambar persegi panjang
def draw_rectangle(color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(300)
        t.right(90)
        t.forward(100)
        t.right(90)
    t.end_fill()

# bagian putih
draw_rectangle("white")

# pindah ke bawah untuk merah
t.penup()
t.goto(-150, -50)
t.pendown()

# bagian merah
draw_rectangle("red")

t.hideturtle()
turtle.done()