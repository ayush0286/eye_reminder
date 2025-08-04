import tkinter as tk
from threading import Timer
import random
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
import threading

# Global flag to track if reminders are paused
is_paused = False

# List of random prefaces for the reminder
prefaces = [
    "Don't forget to rest your eyes!",
    "Time for a quick break!",
    "Eye care reminder:",
    "Take a moment for your eyes:",
    "It's time to relax your eyes!",
    "Your eyes will thank you for this break!"
]


# Function to create an icon for the tray
def create_image():
    # Generate an icon (using a simple circle here)
    width = 64
    height = 64
    image = Image.new("RGB", (width, height), color="black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((8, 8, width - 8, height - 8), fill="yellow")
    return image


# Function to show the reminder
def show_reminder():
    global is_paused

    if is_paused:
        return  # Skip reminder if paused

    preface = random.choice(prefaces)
    message = f"{preface}\n\nTime to rest your eyes!\nLook 20 feet away for 20 seconds."

    # Create a pop-up window for the reminder
    root = tk.Tk()
    root.title("Eye Care Reminder")
    root.geometry("300x120")
    root.eval('tk::PlaceWindow . center')
    label = tk.Label(root, text=message, font=("Arial", 12), wraplength=280)
    label.pack(pady=20)
    button = tk.Button(root, text="Got it!", command=root.destroy)
    button.pack()
    root.attributes('-topmost', True)

    # Create a full-screen black screen overlay for 20 seconds
    black_screen = tk.Tk()
    black_screen.configure(bg='black')
    black_screen.attributes('-fullscreen', True)  # Make window full screen
    black_screen.attributes('-topmost', True)  # Keep it on top
    black_screen.after(20000, lambda: black_screen.destroy())  # Destroy after 20 seconds

    # Start the black screen and pop-up simultaneously
    threading.Thread(target=lambda: black_screen.mainloop(), daemon=True).start()

    root.mainloop()

    # Schedule next reminder with a random interval between 15-19 minutes
    if not is_paused:
        random_interval = random.randint(15, 19) * 60  # Random interval in seconds
        Timer(random_interval, show_reminder).start()


# Function to pause the reminders
def pause_reminders(icon, item):
    global is_paused
    is_paused = True
    icon.icon = create_image()  # Change icon to indicate paused state


# Function to resume the reminders
def resume_reminders(icon, item):
    global is_paused
    is_paused = False
    icon.icon = create_image()  # Change icon back to normal


# Function to set up the system tray
def setup_tray():
    icon = pystray.Icon("eye_reminder", create_image(), menu=pystray.Menu(
        item("Pause", pause_reminders),
        item("Resume", resume_reminders),
        item("Quit", exit_app)
    ))

    # Run the tray icon
    icon.run()


# Function to exit the app gracefully
def exit_app(icon, item):
    global is_paused
    is_paused = True
    icon.stop()


# Start the tray icon in a separate thread
tray_thread = threading.Thread(target=setup_tray, daemon=True)
tray_thread.start()

# Create the Tkinter root window before starting the timer
root = tk.Tk()
root.withdraw()  # Hide the root window since we don't need it for the main window

# Start the first reminder after a random interval between 15-19 minutes
random_interval = random.randint(15, 19) * 60  # Random interval in seconds
Timer(random_interval, show_reminder).start()

# Start the Tkinter main loop (which is necessary for Tkinter to work properly)
root.mainloop()
