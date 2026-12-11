
# Rehearsal Scene Loop Cards

## Project Overview

Rehearsal Scene Loop Cards is a Python-based desktop application designed to help theatre stage managers organize scenes, manage performers, track rehearsal progress and practise scenes using an automatic rehearsal loop.

The application provides a user-friendly graphical interface built using Python Tkinter.

## Objectives

- Organize theatre scenes.
- Maintain scene and performer information.
- Track rehearsal duration.
- Monitor rehearsal status.
- Automatically move between scenes.
- Repeat rehearsal sequences.
- Save scene information for future sessions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Desktop graphical interface |
| ttk | Tables and interface components |
| JSON | Data storage |
| datetime | Record creation timestamps |
| os | File management |

## Main Features

### 1. Scene Management
- Add new scenes.
- Update existing scenes.
- Delete selected scenes.
- Clear input fields.

### 2. Performer Management
- Store performer names.
- Associate performers with scenes.
- Organize scenes by act number.

### 3. Rehearsal Status Tracking

The application supports three statuses:

- Pending
- Rehearsing
- Completed

### 4. Rehearsal Loop

- Start the rehearsal loop.
- Display the current scene.
- Automatically count down scene duration.
- Move to the next scene.
- Repeat all scenes automatically when enabled.
- Stop rehearsal at any time.

### 5. Dashboard

Displays:
- Total scenes.
- Pending scenes.
- Rehearsing scenes.
- Completed scenes.

### 6. Data Persistence

Scene details are stored in a JSON file named `scenes.json`.

The application automatically saves information when scenes are added, updated or deleted.

Saved information is loaded when the application starts again.

## Project Structure

```text
Rehearsal_Scene_Loop_Cards/
│
├── main.py
├── README.md
├── IBMBobUsage.md
└── scenes.json
```

Note: scenes.json is generated automatically when the application saves its first scene.

## Installation Requirements

- Python 3.9 or later.
- Visual Studio Code.
- Python extension for VS Code.

Tkinter is included with most standard Windows Python installations.

No external Python packages are required.

## How to Run

### Step 1: Open the project folder

Open Rehearsal_Scene_Loop_Cards in Visual Studio Code.

### Step 2: Open the terminal

Select:

Terminal → New Terminal

### Step 3: Check Python

```powershell
python --version
```

### Step 4: Run the application

```powershell
python main.py
```

If the `python` command is unavailable, try:

```powershell
py main.py
```

## How to Use

1. Launch the application.
2. Enter a scene name.
3. Enter the act number.
4. Enter performer names.
5. Enter the scene duration in minutes.
6. Select the rehearsal status.
7. Add optional scene notes.
8. Click ADD SCENE.
9. Select a scene from the inventory to edit or delete it.
10. Click START LOOP to begin rehearsal.
11. Use NEXT SCENE to move forward manually.
12. Enable automatic repeat to continuously repeat all scenes.
13. Click STOP LOOP to stop the rehearsal.

## Testing

| Test Case | Expected Result |
|---|---|
| Add a scene | Scene appears in inventory |
| Add incomplete information | Validation message |
| Enter invalid act number | Validation error |
| Enter invalid duration | Validation error |
| Update a scene | Scene information changes |
| Delete a scene | Scene is removed |
| Start rehearsal | Countdown begins |
| Next scene | Next scene is displayed |
| Stop rehearsal | Countdown stops |
| Enable automatic repeat | Scenes repeat |
| Restart application | Saved scenes are loaded |

## Limitations

- No cloud synchronization.
- No multi-user login.
- Performer details are entered manually.
- Scene information is stored locally.
- Rehearsal timing is based on the entered duration.

## Future Enhancements

- SQLite database integration.
- Individual performer profiles.
- Rehearsal calendar.
- Audio and video rehearsal references.
- Export rehearsal reports to PDF.
- Multiple theatre project management.
- Email and notification integration.

## Conclusion

Rehearsal Scene Loop Cards provides a simple and effective way to manage theatre rehearsal sequences.

The project demonstrates Python programming, Tkinter GUI development, event-driven programming, JSON data handling, validation and timer-based automation.
