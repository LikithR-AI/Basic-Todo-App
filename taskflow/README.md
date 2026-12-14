# TaskFlow

A simple full-stack task management application built with Flask, SQLite, Bootstrap 5, HTML, CSS, and JavaScript.

## Setup

From `/home/likes/Todo_app`:

```bash
source env/bin/activate
python -m pip install -r taskflow/requirements.txt
```

The SQLite database is created automatically at `taskflow/instance/tasks.db` the first time the app starts.

## Run

```bash
cd taskflow
python app.py
```

Open http://127.0.0.1:5000 in a browser.

## Features

- Add, edit, complete, reopen, and delete tasks
- Filter pending and completed tasks
- View total, pending, and completed task statistics
- Responsive Bootstrap dashboard
- Server-side and browser-side title validation
- SQLite persistence
