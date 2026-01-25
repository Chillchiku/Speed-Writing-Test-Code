import time
from tkinter import *
import textwrap
from level import difficulty_level
from speed import writing_speed

BLUE= "#AAC4F5"
DBLUE= "#161E54"
YELLOW= "#FFF8DE"
ORANGE = "#FEC288"
FONT_NAME= "Courier"
GREEN = "#A8DF8E"
class Timer:
    def __init__(self, root,duration=60, update_callback= None, finish_callback= None):
        self.root = root
        self.duration =  duration
        self.time_left = duration
        self.update_callback = update_callback
        self.finish_callback = finish_callback

    def start(self):
        self.countdown()

    def countdown(self):
        if self.time_left > 0:
            self.time_left -= 1
            if self.update_callback:
                self.update_callback(self.time_left)

            self.root.after(1000,self.countdown) #after lets you call a function after a delay in ms
        else:
            if self.finish_callback:
                self.finish_callback()
class InterFace:
    def __init__(self):
        self.timer = None
        self.text = None
        self.level_chosen = None
        self.window = Tk()
        self.window.title("SPEET TEST")
        self.window.config(padx= 100, pady= 50, bg= BLUE)

        #creating canvas
        self.canvas = Canvas(width= 500, height= 300, bg= BLUE, highlightthickness= 0)
        self.label = self.canvas.create_text(
            250,150,text= "SPEED WRITING TEST", fill= DBLUE, font=(FONT_NAME,35, "bold"))
        self.canvas.grid(column=1, row=1)

        #Timer Label
        self.timer_label = Label(self.window, text="Time: 60", font=(FONT_NAME, 16))
        self.timer_label.grid(column= 1, row= 3, pady= 10)

        self.easy_level = Button(text="EASY", highlightthickness= 0, width= 7, fg= DBLUE, command= self.easy_mode)
        self.easy_level.grid(column= 0, row= 2)

        self.med_level = Button(text="MEDIUM", highlightthickness=0, width= 7, fg=DBLUE, command= self.med_mode)
        self.med_level.grid(column= 1, row= 2)

        self.hard_level = Button(text="HARD", highlightthickness=0, width= 7, fg=DBLUE,command= self.hard_mode)
        self.hard_level.grid(column= 2, row= 2)

        self.window.mainloop()

    def start_timer(self, duration=60):
        self.timer = Timer(
            root= self.window,
            duration= duration,
            update_callback= self.update_timer,
            finish_callback= self.time_up
        )
        self.timer.start()
    def update_timer(self, time_left):
        self.timer_label.config(text=f"Time: {time_left}")

    def time_up(self):
        user_input = self.text.get("1.0","end-1c").strip()
        results = writing_speed(user_input, self.level_chosen, self.timer.duration)
        self.timer_label.config(text=f"Time's Up! WORDS PER MIN:{results['WPM']}, Accuracy:{results['Accuracy']}")

    def setup_mode(self, text, bg_color, font_size, duration):
        wrapped = textwrap.fill(text, width=40)
        self.window.config(bg=bg_color)
        self.canvas.config(bg=bg_color)
        self.canvas.itemconfig(self.label, text=wrapped, font=(FONT_NAME, font_size))
        self.canvas.grid(column=1, row=0, pady=2)

        self.easy_level.grid_forget()
        self.med_level.grid_forget()
        self.hard_level.grid_forget()

        if self.text is None:
            self.text = Text(self.window, width=50, height=6, font=(FONT_NAME, 14))
            self.text.grid(column=1, row=1, pady=10)

        self.start_timer(duration)

    def get_user_input(self):
        return self.text.get("1.0", "end-1c").strip()

    def easy_mode(self):
        self.level_chosen = difficulty_level['easy']
        self.setup_mode(self.level_chosen, GREEN, 15,30)

    def med_mode(self):
        self.level_chosen = difficulty_level['med']
        self.setup_mode(self.level_chosen, BLUE, 15, 45)


    def hard_mode(self):
        self.level_chosen = difficulty_level['hard']
        self.setup_mode(self.level_chosen, ORANGE, 15, 60)


