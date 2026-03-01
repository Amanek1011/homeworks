import turtle

# Настройка экрана
screen = turtle.Screen()
screen.title("Пинг-Понг")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)  # Отключаем автообновление экрана

# Левая ракетка
left_paddle = turtle.Turtle()
left_paddle.speed(0)
left_paddle.shape("square")
left_paddle.color("white")
left_paddle.shapesize(stretch_wid=6, stretch_len=1)
left_paddle.penup()
left_paddle.goto(-350, 0)

# Правая ракетка
right_paddle = turtle.Turtle()
right_paddle.speed(0)
right_paddle.shape("square")
right_paddle.color("white")
right_paddle.shapesize(stretch_wid=6, stretch_len=1)
right_paddle.penup()
right_paddle.goto(350, 0)

# Мяч
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 1.5  # Уменьшена скорость мяча по X
ball.dy = 1.5  # Уменьшена скорость мяча по Y


# Управление ракетками
def left_paddle_up():
    if left_paddle.ycor() < 250:
        left_paddle.sety(left_paddle.ycor() + 20)


def left_paddle_down():
    if left_paddle.ycor() > -240:
        left_paddle.sety(left_paddle.ycor() - 20)


def right_paddle_up():
    if right_paddle.ycor() < 250:
        right_paddle.sety(right_paddle.ycor() + 20)


def right_paddle_down():
    if right_paddle.ycor() > -240:
        right_paddle.sety(right_paddle.ycor() - 20)


# Привязка клавиш к функциям
screen.listen()
screen.onkeypress(left_paddle_up, "w")
screen.onkeypress(left_paddle_down, "s")
screen.onkeypress(right_paddle_up, "Up")
screen.onkeypress(right_paddle_down, "Down")

# Основной игровой цикл
while True:
    screen.update()  # Обновление экрана

    # Движение мяча
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Отскок от верхней и нижней границы
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.dy *= -1

    # Отскок от ракеток
    if (ball.xcor() > 340 and ball.xcor() < 350) and (
            right_paddle.ycor() - 50 < ball.ycor() < right_paddle.ycor() + 50):
        ball.setx(340)
        ball.dx *= -1

    if (ball.xcor() < -340 and ball.xcor() > -350) and (
            left_paddle.ycor() - 50 < ball.ycor() < left_paddle.ycor() + 50):
        ball.setx(-340)
        ball.dx *= -1

    # Обнуление мяча, если он улетел за границы
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1

    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1

    # Замедление обновления экрана
    turtle.time.sleep(0.005)