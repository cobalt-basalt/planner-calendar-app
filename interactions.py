from calendar_screen import CalendarScreen
from planner_screen import PlannerScreen

class Interactions:
    def __init__(self, layout, today):
        self.layout = layout
        self.selected_day = None
        self.today = today
        self.options_screen = self.layout.current_screen
        self.calendar_screen = None
        self.planner_screen = None

        options = self.layout.current_screen

        for widget in (options.calendar_card, options.calendar_title):
            widget.bind("<Button-1>", lambda event: self.open_calendar())
            widget.bind("<Enter>", lambda event, f = options.calendar_card: self.on_hover(f))
            widget.bind("<Leave>", lambda event, f = options.calendar_card: self.on_leave(f))

        for widget in (options.planner_card, options.planner_title):
                widget.bind("<Button-1>", lambda event: self.open_planner())
                widget.bind("<Enter>", lambda event, f = options.planner_card: self.on_hover(f))
                widget.bind("<Leave>", lambda event, f = options.planner_card: self.on_leave(f))

    def open_calendar(self, event = None):
        if self.calendar_screen is None:
            self.calendar_screen = CalendarScreen(self.layout, self.layout.title_font, self.layout.body_font, self.today)

            for day, frame in self.calendar_screen.day_frames.items():
                for widget in [frame] + frame.winfo_children():
                    widget.bind("<Button-1>", lambda event, d = day: self.on_day_click(d))
                    widget.bind("<Enter>", lambda event, f = frame: self.on_hover(f))
                    widget.bind("<Leave>", lambda event, f = frame: self.on_leave(f))
            self.calendar_screen.back_button.configure(command = self.open_options)
        
        self.layout.current_screen.pack_forget()
        self.layout.current_screen = self.calendar_screen
        self.layout.current_screen.pack(fill = "both", expand = True)
        self.layout.update_idletasks()

    def open_planner(self, event = None):
        if self.planner_screen is None:
            self.planner_screen = PlannerScreen(self.layout, self.layout.title_font, self.layout.body_font)

            for day, frame in self.planner_screen.day_frames.items():
                for widget in [frame] + frame.winfo_children():
                    widget.bind("<Button-1>", lambda event, d = day: self.on_day_click(d))
                    widget.bind("<Enter>", lambda event, f = frame: self.on_hover(f))
                    widget.bind("<Leave>", lambda event, f = frame: self.on_leave(f))
            self.planner_screen.back_button.configure(command = self.open_options)
            
        self.layout.current_screen.pack_forget()
        self.layout.current_screen = self.planner_screen
        self.layout.current_screen.pack(fill = "both", expand = True)
        self.layout.update_idletasks()

    def open_options(self):
        if self.layout.current_screen.popup_frame is not None:
            self.layout.current_screen.popup_frame.place_forget()
        self.layout.current_screen.pack_forget()
        self.layout.current_screen = self.options_screen
        self.layout.current_screen.pack(fill = "both", expand = True)
        self.layout.update_idletasks()

    def on_day_click(self, day):
        self.selected_day = day
        self.layout.current_screen.show_popup(day)
        self.layout.current_screen.add_button.configure(command = self.on_add_event)
    
    def on_hover(self, frame):
        frame.configure(border_color = "#3B8ED0")
    
    def on_leave(self, frame):
        frame.configure(border_color = "gray30")

    def on_add_event(self):
        event_text = self.layout.current_screen.event_entry.get()
        if event_text.strip():
            event_button = self.layout.current_screen.create_event_widget(self.selected_day, event_text)