# Eye Reminder

A simple desktop application that reminds you to take a break and follow the 20/20/20 rule to prevent eye strain.

## Features

- Pops up a dialog box at random intervals between 15-19 minutes.
- Displays a reminder to look away from the screen and rest your eyes.
- Can be paused or resumed via the system tray icon.
- Includes a 20-second full-screen black overlay to encourage eye rest.

## Requirements

This project requires the following Python libraries:

- `pystray`
- `Pillow`
- `tkinter` (should come with Python by default)
- `threading`
- `random`

## Installation

### Prerequisites

- Python 3.x
- `pip` for installing dependencies

### Install Dependencies

Run the following command to install the required dependencies:

```bash
pip install -r requirements.txt
```

### Usage: Running the Script

To run the reminder script, use the following command:
```bash
python eye_reminder.py
```

Pausing/Resuming

You can pause or resume the reminders using the system tray icon

## Packaging for Windows (.exe)

To make the application easier to distribute and run on Windows, you can convert the script into a **.exe** file using **`pyinstaller`**.

### 1. Install PyInstaller

First, you need to install **`pyinstaller`**:

```bash
pip install pyinstaller
```
### 2. Create the .exe File

In your project directory, run the following command:

```bash
pyinstaller --onefile --windowed --add-data "icon.ico;." eye_reminder.py
```

**Explanation of the command:**
- `--onefile`: Packages everything into a single executable file.
- `--windowed`: Prevents a command prompt window from opening when the app runs (useful for GUI apps).
- `--add-data "icon.ico;."`: Ensures the `icon.ico` file is bundled with the executable.
- `eye_reminder.py`: The main Python script to convert into an `.exe`.

This will create a `dist` folder in your project directory, and inside it, you'll find **`eye_reminder.exe`**.

### 3. Add the `.exe` to Startup

To make the application start automatically when Windows boots, add it to the **Startup folder**.

1. **Locate the Startup folder**:
   - Press `Windows + R`, type `shell:startup`, and hit Enter. This opens the **Startup** folder.

2. **Create a Shortcut**:
   - In the `dist` folder, right-click on **`eye_reminder.exe`** and select **Create shortcut**.
   
3. **Move the Shortcut**:
   - Move the shortcut to the **Startup** folder you opened in step 1.

Now, every time you log in to your computer, the **Eye Reminder** app will automatically start.