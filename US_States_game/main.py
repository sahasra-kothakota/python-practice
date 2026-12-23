import turtle
import pandas
screen = turtle.Screen()
screen.title("US States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

guessed_states = []
points = 0

answer_state = screen.textinput(title= f"{points}/50",prompt="what's another states name?").title()
data = pandas.read_csv("50_states.csv")
states = data["state"].to_list()

writer_dan = turtle.Turtle()
writer_dan.hideturtle()
writer_dan.penup()

while points < 50:
    if answer_state == "Exit":
        missing_states = [state for state in states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_you_missed.csv")
        break              

    if answer_state in states and answer_state not in guessed_states:
        row = data[data["state"] == answer_state]
        x_coor = int(row["x"].item())
        y_coor = int(row["y"].item())

        dan = turtle.Turtle()
        dan.hideturtle()
        dan.penup()
        dan.goto(x_coor,y_coor)
        dan.write(f"{answer_state}",align="center",font=("Times New Roman",8,"bold"))
        points += 1
        answer_state = screen.textinput(title= f"{points}/50",prompt="what's another states name?").title()
    else:
        answer_state = screen.textinput(title= f"{points}/50",prompt="what's another states name?").title()
    if points == 50:
        writer_dan.color("purple")
        writer_dan.goto(0, 0)
        writer_dan.write("YOU WIN!", align="center", font=("Bradley Hand ITC", 24, "bold"))




screen.exitonclick()