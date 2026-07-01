"""
Task 4: Flask Mini Project - Simple Task Manager
---------------------------------------------------
Goal: Demonstrate Flask routing, templates, GET/POST form handling,
and basic CRUD operations, with a clean Bootstrap UI.

Data is stored in tasks.json (file-based storage, no database needed).
"""

from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "tasks.json"


# ---------------------------------------------------------
# Helper functions for file-based "database"
# ---------------------------------------------------------
def load_tasks():
    """Read tasks from the JSON file. Return empty list if file missing."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    """Write the tasks list back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


# ---------------------------------------------------------
# ROUTES
# ---------------------------------------------------------
@app.route("/")
def index():
    """READ: show all tasks."""
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["GET", "POST"])
def add_task():
    """CREATE: show a form (GET) and handle submission (POST)."""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        priority = request.form.get("priority", "Low")

        if title:  # basic validation
            tasks = load_tasks()
            new_id = (max([t["id"] for t in tasks], default=0)) + 1
            tasks.append({"id": new_id, "title": title, "priority": priority, "done": False})
            save_tasks(tasks)
        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    """UPDATE: toggle a task's completed status."""
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    """DELETE: remove a task by id."""
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
