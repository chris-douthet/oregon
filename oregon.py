import turtle

#Quiz
correct_answer = "salem"
attempts = 3

for i in range(attempts):
    user_answer = input("What is the capital of Oregon? ").strip().lower()
    if user_answer == correct_answer:
        print("Correct!")
        break
    else:
        if i < attempts - 1:
            print("Try Again!")
        else:
            print("Out of attempts! The capital is Salem.")
            exit()

#Turtle Settings
screen = turtle.Screen()
screen.title("Oregon Outline")

t = turtle.Turtle()
t.speed(3)

#Turtle Drawing
t.penup()
t.goto(-150, 100)
t.pendown()
t.forward(50)
t.right(90)
t.forward(50)
t.left(90)
t.forward(75)
t.left(90)
t.forward(10)
t.right(90)
t.forward(50)
t.right(90)
t.forward(5)
t.left(90)
t.forward(100)
t.left(90)
t.forward(25)
t.right(90)
t.forward(150)
t.right(90)
t.forward(100)
t.right(90)
t.forward(15)
t.left(90)
t.forward(200)
t.right(90)
t.forward(410)
t.right(90)
t.goto(-150, 100)

# Mark Salem (approximate location)
t.penup()
t.goto(-110, 0)
t.dot(12, "red")
t.write(" Salem", font=("Arial", 12, "bold"))

turtle.done()
