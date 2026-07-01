"""
Task 1: Python File Handling & Automation
-------------------------------------------
Goal: Demonstrate reading/writing txt & csv files, automating file
operations (rename, move, delete), and proper exception handling.

Folder structure used by this script (created automatically):
    data/            -> sample input files live here
    processed/       -> files get moved here after processing
"""

import os
import csv
import shutil

# ---------------------------------------------------------
# SETUP: Create working folders if they don't already exist
# ---------------------------------------------------------
DATA_DIR = "data"
PROCESSED_DIR = "processed"

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(PROCESSED_DIR, exist_ok=True)


# ---------------------------------------------------------
# 1. WRITE & READ A TEXT FILE
# ---------------------------------------------------------
def write_text_file(filename, lines):
    """Write a list of strings to a text file, one per line."""
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, "w") as f:
            for line in lines:
                f.write(line + "\n")
        print(f"[OK] Text file written: {path}")
    except IOError as e:
        # Catches problems like permission errors / disk issues
        print(f"[ERROR] Could not write {path}: {e}")


def read_text_file(filename):
    """Read and print contents of a text file, handling missing files."""
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, "r") as f:
            content = f.read()
        print(f"[OK] Contents of {filename}:\n{content}")
        return content
    except FileNotFoundError:
        # Specific exception for a missing file
        print(f"[ERROR] File not found: {path}")
        return None


# ---------------------------------------------------------
# 2. WRITE & READ A CSV FILE
# ---------------------------------------------------------
def write_csv_file(filename, header, rows):
    """Write tabular data to a CSV file."""
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)   # column names
            writer.writerows(rows)    # data rows
        print(f"[OK] CSV file written: {path}")
    except IOError as e:
        print(f"[ERROR] Could not write {path}: {e}")


def read_csv_file(filename):
    """Read and print rows from a CSV file."""
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, "r", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)
        print(f"[OK] CSV contents of {filename}:")
        for row in rows:
            print(row)
        return rows
    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
        return None


# ---------------------------------------------------------
# 3. AUTOMATE FILE OPERATIONS: RENAME, MOVE, DELETE
# ---------------------------------------------------------
def rename_file(old_name, new_name):
    """Rename a file inside DATA_DIR."""
    old_path = os.path.join(DATA_DIR, old_name)
    new_path = os.path.join(DATA_DIR, new_name)
    try:
        os.rename(old_path, new_path)
        print(f"[OK] Renamed {old_name} -> {new_name}")
    except FileNotFoundError:
        print(f"[ERROR] Cannot rename, file not found: {old_path}")
    except FileExistsError:
        print(f"[ERROR] A file already exists named: {new_path}")


def move_file(filename, destination_dir):
    """Move a file from DATA_DIR to another directory."""
    src = os.path.join(DATA_DIR, filename)
    dst = os.path.join(destination_dir, filename)
    try:
        shutil.move(src, dst)
        print(f"[OK] Moved {filename} -> {destination_dir}/")
    except FileNotFoundError:
        print(f"[ERROR] Cannot move, file not found: {src}")
    except shutil.Error as e:
        print(f"[ERROR] Move failed: {e}")


def delete_file(filename, directory):
    """Delete a file, handling the case where it doesn't exist."""
    path = os.path.join(directory, filename)
    try:
        os.remove(path)
        print(f"[OK] Deleted {path}")
    except FileNotFoundError:
        print(f"[ERROR] Cannot delete, file not found: {path}")
    except PermissionError:
        print(f"[ERROR] Permission denied while deleting: {path}")


# ---------------------------------------------------------
# MAIN: Demo run that exercises every function above
# ---------------------------------------------------------
if __name__ == "__main__":
    print("=== STEP 1: Text File Demo ===")
    write_text_file("notes.txt", ["Hello, this is line 1", "Second line of notes"])
    read_text_file("notes.txt")

    print("\n=== STEP 2: CSV File Demo ===")
    write_csv_file(
        "students.csv",
        header=["Name", "Marks"],
        rows=[["Aman", 88], ["Riya", 92], ["Karan", 75]],
    )
    read_csv_file("students.csv")

    print("\n=== STEP 3: Try reading a file that doesn't exist (error handling demo) ===")
    read_text_file("missing_file.txt")

    print("\n=== STEP 4: Rename a file ===")
    rename_file("notes.txt", "notes_renamed.txt")

    print("\n=== STEP 5: Move a file to processed/ ===")
    move_file("students.csv", PROCESSED_DIR)

    print("\n=== STEP 6: Delete the renamed text file ===")
    delete_file("notes_renamed.txt", DATA_DIR)

    print("\n=== STEP 7: Try deleting a file that no longer exists (error handling demo) ===")
    delete_file("notes_renamed.txt", DATA_DIR)

    print("\nAll operations complete. Check the 'data/' and 'processed/' folders.")
