Workspace Inspector
Overview
Workspace Inspector is a Python command-line application that scans a directory and generates a summary of its contents.
The program collects information about files and directories, calculates total file size, and displays the results in a formatted report.
This project was built as part of my Software Engineering learning roadmap.
Features
Scans directories and subdirectories.
Counts files and directories.
Calculates the total size of files.
Displays individual file names, extensions, and sizes.
Formats file sizes into B, KB, MB, and GB.
Excludes .git directories from the scan.
Handles empty directories.
Handles invalid directory paths without crashing.
Technologies Used
Python
pathlib
Git
Concepts Practiced
Functions and parameters
Lists and dictionaries
Loops and conditional statements
File and directory handling
Path objects
F-strings and string formatting
Return values
Error handling
Separating data collection from presentation
Git version control
How to Run
Make sure Python is installed.
Open a terminal in the project directory.
Run:

python workspace_inspector.py
The program scans its own project directory by default and displays the report.
Project Structure
01-Workspace-Inspector/
│
├── workspace_inspector.py
└── README.md
Future Improvements
Potential enhancements include:
Allowing users to specify a directory when running the program.
Exporting reports to a file.
Adding additional file information.
Improving report customization.
Learning Outcome
This project provided hands-on practice with Python functions, file-system operationta structures, formatting, and basic testing.
It also reinforced the importance of writing reusable code and handling unexpected input.
