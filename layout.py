import customtkinter as ctk

class OptionsScreen(ctk.CTkFrame):
    def __init__(self, master, title_font, body_font):
        super().__init__(master, fg_color = "transparent")

        center_frame = ctk.CTkFrame(self, fg_color = "transparent")
        center_frame.place(relx = 0.5, rely = 0.5, anchor = "center")

        options_label = ctk.CTkLabel(center_frame, text = "Calendar / Planner", font = title_font)
        options_label.pack(pady = (0, 30), side = "top")

        self.calendar_card = ctk.CTkFrame(center_frame, width = 280, height = 220, border_width = 3, border_color = "gray30", cursor = "hand2")
        self.calendar_card.pack(padx = 15, side = "left", expand = True)
        self.calendar_card.pack_propagate(False)
        self.calendar_title = ctk.CTkLabel(self.calendar_card, text = "Calendar", font = title_font)
        self.calendar_title.pack(expand = True)

        self.planner_card = ctk.CTkFrame(center_frame, width = 280, height = 220, border_width = 3, border_color = "gray30", cursor = "hand2")
        self.planner_card.pack(padx = 15, side = "right", expand = True)
        self.planner_card.pack_propagate(False)
        self.planner_title = ctk.CTkLabel(self.planner_card, text = "Planner", font = title_font)
        self.planner_title.pack(expand = True)

class Layout(ctk.CTk):
    def __init__(self):
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("dark-blue")

        super().__init__()

        self.title_font = ctk.CTkFont(family = "Arial", size = 20, weight="bold")
        self.body_font = ctk.CTkFont(family = "Arial", size = 12)

        #Options screen
        self.title("Calendar/Planner")
        self.geometry("1200x800")

        self.attributes("-alpha", 0.0)

        self.current_screen = OptionsScreen(self, self.title_font, self.body_font)
        self.current_screen.pack(fill = "both", expand = True)

#Add event
#add_button = ctk.CTkButton(event_frame, text = "Add", width = 100)
#add_button.pack(anchor = "se", padx = 5, pady = 5, side = "right")