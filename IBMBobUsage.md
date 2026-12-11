
# IBM Bob Usage Documentation

## Project 13: Rehearsal Scene Loop Cards

### 1. Project Information

Project Name: Rehearsal Scene Loop Cards

Programming Language: Python

GUI Framework: Tkinter

Development Environment: Visual Studio Code

Purpose: Theatre rehearsal scene organization and automatic rehearsal loop management.

### 2. IBM Bob Development Workflow

IBM Bob can be used as an AI coding assistant to help develop, review, debug and improve the application.

### 3. Project Requirements

The application should provide:

1. Scene creation and management.
2. Performer information management.
3. Act number management.
4. Scene duration management.
5. Rehearsal status tracking.
6. Scene notes.
7. Automatic countdown timer.
8. Next scene navigation.
9. Automatic rehearsal repetition.
10. Dashboard statistics.
11. JSON-based data persistence.
12. Input validation.

### 4. Main Application Files

| File | Description |
|---|---|
| main.py | Main Python application |
| README.md | Project documentation |
| IBMBobUsage.md | AI development documentation |
| scenes.json | Automatically generated data file |

### 5. Development Instructions

The application is developed using:

- Python classes and objects.
- Tkinter widgets.
- ttk Treeview.
- Event-driven functions.
- JSON serialization.
- File handling.
- Tkinter after() timer scheduling.
- Exception handling.

### 6. IBM Bob Code Review Checklist

Verify the following:

- Application launches without errors.
- All required input fields are validated.
- Scene IDs are unique.
- Scene creation works correctly.
- Scene updating works correctly.
- Scene deletion works correctly.
- Dashboard statistics are accurate.
- Countdown timer works correctly.
- Next Scene functionality works correctly.
- Automatic repetition works correctly.
- Stop Loop cancels the timer.
- Scene information persists after restarting.
- Invalid JSON data is handled safely.

### 7. Testing Instructions

Run:

```powershell
python main.py
```

Test the following:

1. Create three sample scenes.
2. Assign different performers.
3. Set different durations.
4. Check dashboard statistics.
5. Update one scene.
6. Delete one scene.
7. Start the rehearsal loop.
8. Check the countdown.
9. Test Next Scene.
10. Test automatic repetition.
11. Stop the rehearsal.
12. Close and reopen the application.
13. Verify that saved scenes remain available.

### 8. Expected Result

A functional desktop application that allows theatre stage managers to create scene cards, organize rehearsals, track scene progress and automatically repeat rehearsal sequences.

### 9. Completion Criteria

The project is considered complete when:

- The Python application launches successfully.
- All CRUD operations work.
- The rehearsal timer operates correctly.
- Scene navigation works.
- Automatic loop functionality works.
- Dashboard statistics update correctly.
- JSON data is saved and restored.
- No major runtime errors occur.

### 10. Conclusion

IBM Bob supports the development process through code generation, code review, debugging and testing assistance.

The completed project demonstrates practical Python GUI development and theatre rehearsal management.
