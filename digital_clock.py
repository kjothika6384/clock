#import the modules and function for real time

from tkinter import Tk
from tkinter import Label
import time


#create the function to display the real time
def present_time():
    display_time = time.strftime("%I:%M:%S %p")  #using time module to store the time  
    time_display.config(text=display_time) #time is displayed in window
    time_display.after(200,present_time) #after the time display 200 mile sec again it call the function

#create window
root  = Tk()

root.title("Digital Clock")  #title of the window

#Label display text or image in the window
time_display = Label(root,text="", font=("arial",100), bg="black",fg="white")
time_display.pack()  #combine all as pack

present_time()  #function call

root.mainloop()  #run the window
