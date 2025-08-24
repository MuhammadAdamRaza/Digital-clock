import tkinter as tk
import time
from tkinter import font

def update_clock():
    current_time = time.strftime('%H:%M:%S')
    current_date = time.strftime('%A, %B %d, %Y')
    label_time.config(text=current_time)
    label_date.config(text=current_date)
    root.after(1000, update_clock)

def toggle_fullscreen(event=None):
    root.attributes('-fullscreen', not root.attributes('-fullscreen'))

def quit_app(event=None):
    root.destroy()

# Create main window
root = tk.Tk()
root.title("Digital Clock")
root.configure(bg='black')

# Make window fullscreen and set escape key to exit
root.attributes('-fullscreen', True)
root.bind('<Escape>', quit_app)
root.bind('<F11>', toggle_fullscreen)


time_font = font.Font(family='Courier New', size=90, weight='bold')
date_font = font.Font(family='Arial', size=28)


label_time = tk.Label(
    root, 
    font=time_font, 
    bg='black', 
    fg='#00FF00',
    pady=20
)
label_time.pack(expand=True)


label_date = tk.Label(
    root, 
    font=date_font, 
    bg='black', 
    fg='#00FF00'
)
label_date.pack(expand=True)


instruction = tk.Label(
    root,
    text="Press F11 to toggle fullscreen | Press ESC to exit",
    font=('Arial', 14),
    bg='black',
    fg='#444444'
)
instruction.pack(side='bottom', pady=20)


update_clock()

root.mainloop()