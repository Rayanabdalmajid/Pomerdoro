from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset():
   window.after_cancel(timer)
   title_label["text"] = "Timer"
   canvas.itemconfig(timer_text, text= "00:00")
   check_mark.config(text= "")
   global reps
   reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
   global reps
   reps += 1

   work_sec = WORK_MIN * 60
   short_break_sec = SHORT_BREAK_MIN * 60
   long_break_sec = LONG_BREAK_MIN * 60

   if reps % 8 == 0:
      count_down(long_break_sec)
      title_label.config(text= "Break", fg=RED)
   elif reps % 2 == 0:
      count_down(short_break_sec)
      title_label.config(text= "Break", fg=PINK)
   else:
      count_down(work_sec)
      title_label.config(text= "Work", fg=GREEN)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
   min_remain = math.floor(count/60)
   sec_remain = count % 60
   if sec_remain < 10:
      sec_remain = f"0{sec_remain}"

   canvas.itemconfig(timer_text, text= f"{min_remain}:{sec_remain}")

   if count > 0:
      global timer
      timer = window.after(1000, count_down, count - 1)

   else:
      start_timer()
      marks = ""
      work_sessions = math.floor(reps/2)
      for _ in range(work_sessions):
         marks += "✔"
      check_mark.config(text=marks)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=50, pady=50, bg=YELLOW)


title_label = Label(fg=GREEN, bg=YELLOW, text="Timer", font=(FONT_NAME, 35, "bold"))
title_label.grid(column=1, row=0)

canvas = Canvas(bg=YELLOW, width= 200, height=224, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")

the_image = canvas.create_image(100, 112, image=tomato)
timer_text = canvas.create_text(100, 130, text="00:00", font=(FONT_NAME, 26, "bold"), fill="white")
canvas.grid(column=1, row=1)

check_mark = Label(fg=GREEN, bg=YELLOW, font=(FONT_NAME, 14))
check_mark.grid(column=1, row=3)

start_button = Button(text="Start", bg="white",highlightthickness=0, borderwidth=0, command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text="Reset", bg="white", highlightthickness=0, borderwidth=0, command=reset)
reset_button.grid(column=2, row=2)


window.mainloop()



