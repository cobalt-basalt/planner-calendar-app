Planner & Calendar Desktop Application

A lightweight desktop application built in Python using CustomTkinter for organizing weekly schedules and viewing current week calendar layouts.

Current Features

• Mode Navigation: Launches to a central selection screen allowing users to switch between Planner and Calendar views.
• Dynamic Weekday Views: Automatically generates weekday cards using Python's calendar and datetime modules, displaying the active week and current date in Calendar mode.
• Interactive Event Creation: Clicking any weekday card in Planner mode opens a modal popup to add events to that day within the active session.

Project Structure

• main.py — Application entry point that initializes the root window and connects the controller.
• layout.py — Defines the main application window (Layout) and initial selection screen (OptionsScreen).
• interactions.py — Manages screen routing, hover states, and modal event-handling logic (Interactions).
• planner_screen.py — Renders the weekly planner card layout and event creation modal (PlannerScreen).
• calendar_screen.py — Calculates and displays the current week's dates and weekday cards (CalendarScreen).

Setup & Usage

1. Install dependencies:bash
pip install customtkinter
2. Run the application:bash
python main.py
