import os

from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy import func

from config import Config
from models import Task, db


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(config_class)

    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        tasks = Task.query.order_by(Task.created_at.desc()).all()
        return render_dashboard(app, tasks, "all")

    @app.route("/add", methods=["POST"])
    def add_task():
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if not title:
            flash("Task title is required.", "danger")
            return redirect(url_for("index"))

        task = Task(title=title[:200], description=description or None)
        db.session.add(task)
        db.session.commit()
        flash("Task added successfully.", "success")
        return redirect(url_for("index"))

    @app.route("/edit/<int:task_id>", methods=["GET", "POST"])
    def edit_task(task_id):
        task = db.session.get(Task, task_id)
        if task is None:
            flash("Task not found.", "danger")
            return redirect(url_for("index"))

        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()

            if not title:
                flash("Task title is required.", "danger")
                return render_template("edit.html", task=task)

            task.title = title[:200]
            task.description = description or None
            db.session.commit()
            flash("Task updated successfully.", "success")
            return redirect(url_for("index"))

        return render_template("edit.html", task=task)

    @app.route("/delete/<int:task_id>", methods=["POST"])
    def delete_task(task_id):
        task = db.session.get(Task, task_id)
        if task is None:
            flash("Task not found.", "danger")
            return redirect(url_for("index"))

        db.session.delete(task)
        db.session.commit()
        flash("Task deleted successfully.", "success")
        return redirect(url_for("index"))

    @app.route("/complete/<int:task_id>", methods=["POST"])
    def toggle_complete(task_id):
        task = db.session.get(Task, task_id)
        if task is None:
            flash("Task not found.", "danger")
            return redirect(url_for("index"))

        task.completed = not task.completed
        db.session.commit()
        status = "completed" if task.completed else "pending"
        flash(f"Task marked as {status}.", "success")
        return redirect(url_for("index"))

    @app.route("/filter/<status>")
    def filter_tasks(status):
        if status not in {"all", "pending", "completed"}:
            flash("Invalid task filter.", "danger")
            return redirect(url_for("index"))

        query = Task.query
        if status == "pending":
            query = query.filter_by(completed=False)
        elif status == "completed":
            query = query.filter_by(completed=True)

        tasks = query.order_by(Task.created_at.desc()).all()
        return render_dashboard(app, tasks, status)

    def render_dashboard(app_context, tasks, active_filter):
        total_tasks = db.session.scalar(db.select(func.count(Task.id)))
        completed_tasks = db.session.scalar(
            db.select(func.count(Task.id)).where(Task.completed.is_(True))
        )
        pending_tasks = total_tasks - completed_tasks

        return render_template(
            "index.html",
            tasks=tasks,
            active_filter=active_filter,
            total_tasks=total_tasks,
            completed_tasks=completed_tasks,
            pending_tasks=pending_tasks,
        )

    @app.errorhandler(404)
    def not_found(error):
        flash("The requested page could not be found.", "danger")
        return redirect(url_for("index"))

    @app.errorhandler(500)
    def server_error(error):
        db.session.rollback()
        flash("An unexpected error occurred. Please try again.", "danger")
        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
