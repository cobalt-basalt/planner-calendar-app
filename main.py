import customtkinter as ctk
#import matplotlib as plt
import calendar as cal
import datetime as dt
from layout import Layout
from interactions import Interactions

def main():
    #Get today's date
    today = dt.date.today()

    #App layout
    layout = Layout()
    
    #Card interactions
    interactions = Interactions(layout, today)

    layout.update()
    layout.attributes("-alpha", 1.0)

    layout.mainloop()

#Run
if __name__ == "__main__":
    main()