# Task 1: Python File Handling & Automation

## 📌 Goal
Understand Python file handling, automation logic, and exception handling by building a script that reads/writes files and automates common file operations.

## 🛠️ Tech Used
- Python 3
- Built-in modules: `os`, `csv`, `shutil`

## ✨ Features
- Read and write `.txt` files
- Read and write `.csv` files
- Automate file operations: rename, move, and delete files
- Proper `try-except` exception handling for missing files, permission errors, and duplicate names
- Inline comments explaining each step of the logic

## 📂 Project Structure
```
task1_filehandling/
│
├── file_automation.py     # Main script
├── data/                  # Created automatically - sample input files
├── processed/             # Created automatically - files moved here
└── sample_output.txt      # Sample terminal output from a run
```

## ▶️ How to Run
1. Make sure Python 3 is installed:
   ```
   python --version
   ```
2. Open this folder in VS Code (or any terminal) and run:
   ```
   python file_automation.py
   ```
3. Watch the terminal — the script will:
   - Write and read a text file
   - Write and read a CSV file
   - Try reading a missing file (demonstrates error handling)
   - Rename a file
   - Move a file into `processed/`
   - Delete a file
   - Try deleting an already-deleted file (demonstrates error handling)

## 🧠 What I Learned
- How to safely open, read, and write files using Python's `with open()` context manager
- How to use `os` and `shutil` to automate file system operations
- Why `try-except` blocks are essential when working with files, since missing files or permission issues are common in real automation scripts
- How to organize file paths using `os.path.join()` for cross-platform compatibility

## 📸 Sample Output
See `sample_output.txt` for a full run, or the screenshots below.

### Terminal Output
![Terminal Output](screenshots/terminal_output.png)

### Data & Processed Folder Structure
![Folder Structure](screenshots/folder_structure.png)