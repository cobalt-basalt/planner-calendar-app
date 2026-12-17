import customtkinter as ctk
import calendar as cal

class PlannerScreen(ctk.CTkFrame):
    def __init__(self, master, title_font, body_font):
        super().__init__(master, fg_color = "transparent")

        self.title_font = title_font
        self.body_font = body_font

        self.summary_frame = ctk.CTkFrame(self, height = 210)
        self.summary_frame.pack(anchor = "n", padx = 10, pady = (10, 5), fill = "x")
        self.summary_frame.grid_columnconfigure(0, weight = 2)
        self.summary_frame.grid_columnconfigure(1, weight = 1)
        self.summary_frame.grid_propagate(False)
        self.week_frame = ctk.CTkFrame(self)
        self.week_frame.pack(anchor = "s", padx = 10, pady = (5, 10), fill = "both", expand = True)
        self.breakdown_frame = ctk.CTkFrame(self.summary_frame, height = 200, border_width = 3, border_color = "gray30")
        self.breakdown_frame.grid(row = 0, column = 0, padx = 5, pady = 5, sticky = "nsew")
        self.breakdown_frame.pack_propagate(False)
        self.action_frame = ctk.CTkFrame(self.summary_frame, height = 200, border_width = 3, border_color = "gray30")
        self.action_frame.grid(row = 0, column = 1, padx = 5, pady = 5, sticky = "nsew")
        self.action_frame.pack_propagate(False)

        self.back_button = ctk.CTkButton(self.action_frame, text = "← Back", width = 100)
        self.back_button.pack(anchor = "se", padx = 10, pady = 10, side = "right")

        self.popup_frame = None
        self.popup_title = None

        self.add_button = None
        self.event_entry = None
        self.selected_day = None

        self.cal = cal.Calendar(firstweekday = cal.SUNDAY)

        self.day_frames = {}
        
        for weekday_idx in self.cal.iterweekdays():
            day = cal.day_name[weekday_idx]
            frame = ctk.CTkFrame(self.week_frame, border_width = 3, border_color = "gray30", cursor = "hand2")
            frame.pack(padx = 5, pady = 5, fill = "both", expand = True, side = "left")
            frame.pack_propagate(False)
            
            day_label = ctk.CTkLabel(frame, text = f"{day}", font = self.title_font)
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

            self.event_entry = ctk.CTkEntry(self.popup_frame, width = 250, placeholder_text = "Enter Event Name:")
            self.event_entry.pack(padx = 5, pady = 5, expand = True, side = "top")

            self.add_button = ctk.CTkButton(self.popup_frame, text = "Add")
            self.add_button.pack(padx = 5, pady = 5, expand = True, side = "bottom")

        else:
            self.event_entry.delete(0, "end")
            self.focus()
            self.event_entry.configure(placeholder_text = "Enter Event Name:")

        self.popup_title.configure(text = f"Add Event - {day}")
        self.popup_frame.place(relx = .5, rely = .5, anchor = "center")
        self.popup_frame.lift()

    def create_event_widget(self, day, text):
        target_frame = self.day_frames[day]
        event_button = ctk.CTkButton(target_frame, anchor = "w", text = text, font = self.body_font)
        event_button.pack(fill = "x", padx = 10, pady = 3, side = "top")
        self.popup_frame.place_forget()
        return event_button