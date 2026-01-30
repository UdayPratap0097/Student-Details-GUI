from cx_Freeze import setup, Executable

# Dependencies are automatically detected, but it might need
# to be explicit for tkinter
build_exe_options = {
    "packages": ["tkinter", "sqlite3"],
    "excludes": [],
    "include_files": []
}

executables = [
    Executable("student_details.py", base=None)
]

setup(
    name="Student Details GUI",
    version="1.0",
    description="Student Details Management System",
    options={"build_exe": build_exe_options},
    executables=executables
)