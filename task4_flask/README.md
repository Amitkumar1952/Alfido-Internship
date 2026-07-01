# Task Manager - Flask Mini Project

A simple CRUD task manager built with Flask, Jinja2 templates, and Bootstrap.

## Features
- Add tasks with a title and priority (GET shows form, POST saves it)
- Mark tasks done / undo
- Delete tasks
- File-based storage (tasks.json) - no database setup required

## How to run
1. Install Flask: `pip install flask`
2. Run the app: `python app.py`
3. Open http://127.0.0.1:5000 in your browser

## Project structure
```
app.py              -> Flask routes and logic
templates/base.html -> shared layout with Bootstrap
templates/index.html-> task list page
templates/add.html  -> add task form
tasks.json           -> created automatically to store tasks
```
