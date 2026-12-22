# Alarm-Timer-Stopwatch
A modular PyQt5 time-tracking application featuring a dynamic, tri-directional state switcher between Stopwatch, Countdown Timer and Stopwatch modes
It’s a 3-file Python desktop app built with PyQt5 that acts like a two-sided digital clock—one file runs the main window, one handles the stopwatch, and one handles the timer, all wired together so a single button flips you between them

Features

• Dual-Mode Interface: Instantly switch between count-up (Stopwatch) and count-down (Timer) modes without opening multiple windows.
• Modular Architecture: Separation of concerns across three interconnected Python files for clean, maintainable code.
• Standard Controls: Includes Start, Pause/Stop, and Reset functionality for both timing modes.

Project Structure

The application is structured as a closed triangular loop of three decoupled modules:

• Digital_clock.py: Handles time tracking and is an alarm clock also emits a switch signal when user switches to timer or stopwatch
Alarmclock is the main code of the Digital_clock
• Stopwatch.py: Handles elapsed time tracking and emits a switch signal when the user toggles to the timer or stopwatch.
• Timer.py: Handles user-defined countdowns and emits a switch signal to return to the stopwatch or alarm clock.

Prerequisites

• Python 3.7+
• PyQt5

#Before use
You will have to swap out the file names (audio files) and file paths to better fit your device and use
