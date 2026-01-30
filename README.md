# Student Details GUI

A simple GUI application for managing student details using Tkinter and SQLite.

## Features

- Add student details (ID, Name, Course, Marks)
- View all students in a list
- Delete selected student
- Clear input fields

## Requirements

- Python 3.x (Tkinter and SQLite are built-in)

## Installation

1. Clone or download the project.
2. Ensure Python 3.x is installed.

## Usage

Run the application:

```bash
python student_details.py
```

## Deployment

A standalone executable has been created for easy distribution:

- The executable is located in `build/exe.win-amd64-3.12/student_details.exe`
- Copy this file to distribute the app without requiring Python installation.
- The database `students.db` will be created in the same directory as the exe.

To create your own executable:
1. Install cx-Freeze: `pip install cx-Freeze`
2. Run: `python setup.py build`

## Commands

- **Run the app**: `python student_details.py` or `student_details.exe`
- **View students**: The listbox displays all students.
- **Add student**: Fill fields and click "Add Student".
- **Delete student**: Select from list and click "Delete Student".
- **Clear fields**: Click "Clear".

## Database

The application uses SQLite database `students.db` to store student data.