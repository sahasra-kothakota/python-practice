import tkinter as tk
import math
# ---------------------------- CONSTANTS ------------------------------- #
LIGHT_BLUE = "#97abe2"
BLUE = "#4230e7"
PURPLE = "#aa3ad6"
SKY_BLUE = "#85bbec"
FONT_NAME = "Bradley Hand ITC"
WORK_MIN = 45
SHORT_BREAK_MIN = 10
LONG_BREAK_MIN = 35
reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="Timer")
    checkmark.config(text="")
    global reps
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    reps += 1
    if reps % 8 == 0:
        count_down(long_break_sec)
        timer_label.config(text="BREAK",fg=BLUE)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        timer_label.config(text="break",fg=LIGHT_BLUE)
    else:
        count_down(work_sec)
        timer_label.config(text="Work",fg=PURPLE)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec == 0:
        count_sec = "00"
    elif count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "✓"
        checkmark.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #
window = tk.Tk()
window.title("pomodoro timer")
window.config(padx=100,pady=50,bg=SKY_BLUE)

canvas = tk.Canvas(width=200, height=224,bg=SKY_BLUE, highlightthickness=0)
photo = tk.PhotoImage(file="blueberry.png")
canvas.create_image(100, 112, image=photo)
timer_text = canvas.create_text(100,130, text="00:00",fill="white",font=(FONT_NAME,30,"bold"))
canvas.grid(column=1,row=1)

timer_label = tk.Label(text="Timer",font=(FONT_NAME,46,"bold"),fg=PURPLE,bg=SKY_BLUE)
timer_label.grid(column=1,row=0)

start_button = tk.Button(text="Start", command=start_timer)
start_button.grid(column=0,row=2)

reset_button = tk.Button(text="Reset", command=reset_timer)
reset_button.grid(column=2,row=2)

checkmark = tk.Label(fg=PURPLE,bg=SKY_BLUE,font=(FONT_NAME,14,"bold"))
checkmark.grid(column=1,row=3)



window.mainloop()