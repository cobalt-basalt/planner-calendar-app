import customtkinter as ctk
import calendar as cal

class CalendarScreen(ctk.CTkFrame):
    def __init__(self, master, title_font, body_font, today):
        super().__init__(master, fg_color = "transparent")

        self.title_font = title_font
        self.body_font = body_font

        self.summary_frame = ctk.CTkFrame(self)
        self.summary_frame.pack(anchor = "n", padx = 10, pady = (10, 5), fill = "x")
        self.week_frame = ctk.CTkFrame(self)
        self.week_frame.pack(anchor = "s", padx = 10, pady = (5, 10), fill = "both", expand = True)
        self.breakdown_frame = ctk.CTkFrame(self.summary_frame, height = 200, border_width = 3, border_color = "gray30")
        self.breakdown_frame.pack(side = "left", padx = 5, pady = 5, fill = "x", expand = True)
        self.breakdown_frame.pack_propagate(False)
        self.today_frame = ctk.CTkFrame(self.summary_frame, height = 200, border_width = 3, border_color = "green")
        self.today_frame.pack(side = "left", padx = 5, pady = 5, fill = "x", expand = True)
        self.today_frame.pack_propagate(False)
        self.event_frame = ctk.CTkFrame(self.summary_frame, height = 200, border_width = 3, border_color = "gray30")
        self.event_frame.pack(side = "left", padx = 5, pady = 5, fill = "x", expand = True)
        self.event_frame.pack_propagate(False)

        self.back_button = ctk.CTkButton(self.event_frame, text = "← Back", width = 100)
        self.back_button.pack(anchor = "se", padx = 10, pady = 10, side = "right")

        self.popup_frame = None
        self.popup_title = None

        formatted_today = f"{cal.month_name[today.month]} {today.day}, {today.year}"
        date_label = ctk.CTkLabel(self.today_frame, text = f"Today is {formatted_today}", font = self.title_font)
        date_label.pack(anchor = "s", pady = 10)
        self.event_list = []

        self.cal = cal.Calendar(firstweekday = cal.SUNDAY)
        
        month_weeks = self.cal.monthdatescalendar(today.year, today.month)

        current_week = None
        for week in month_weeks:
            if today in week:
                current_week = week
                break
        
        self.day_frames = {}

        for (weekday_idx, date_obj) in zip(self.cal.iterweekdays(), current_week):
            day = cal.day_name[weekday_idx]
            frame = ctk.CTkFrame(self.week_frame, border_width = 3, border_color = "gray30", cursor = "hand2")
            frame.pack(padx = 5, pady = 5, fill = "both", expand = True, side = "left")
            frame.pack_propagate(False)
            
            day_label = ctk.CTkLabel(frame, text = f"{day} ({date_obj.day})", font = self.title_font)
            day_label.pack(padx = 10, pady = (5, 0), side = "top")
            
            horiz_line = ctk.CTkFrame(frame, height = 4, fg_color = "gray25")
            horiz_line.pack(padx = 10, pady = 5, fill = "x")

            self.day_frames[day] = frame

    def show_popup(self, day):
        if self.popup_frame == None:
            self.popup_frame = ctk.CTkFrame(self, width = 600, height = 400, border_width = 3, border_color = "#3B8ED0")
            self.popup_frame.pack_propagate(False)
            self.popup_title = ctk.CTkLabel(self.popup_frame, text = "Add Event", font = self.title_font)
            self.popup_title.pack(pady = 10, side = "top")
        self.popup_title.configure(text = f"Add Event - {day}")
        self.popup_frame.place(relx = .5, rely = .5, anchor = "center")
        self.popup_frame.lift()