from flask import Flask, render_template, request, redirect
from flask_apscheduler import APScheduler
from database import db, Task
from scheduler import check_and_notify
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

scheduler = APScheduler()
scheduler.init_app(app)
scheduler.start()
scheduler.add_job(id="check_tasks", func=check_and_notify, trigger="interval", seconds=60)

@app.route("/")
def index():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        due_time_str = request.form["due_time"]
        email = request.form["email"]

        #Automatically change if datetime-local
        due_time_str = due_time_str.replace("T", " ")

        try:
            datetime.strptime(due_time_str, "%Y-%m-%d %H:%M")
        except ValueError:
            return "❌ Invalid date format! Use YYYY-MM-DD HH:MM"

        new_task = Task(title=title, description=description, due_time=due_time_str, email=email)
        db.session.add(new_task)
        db.session.commit()
        return redirect("/")
    return render_template("add_task.html")

@app.route("/delete/<int:id>")
def delete_task(id):
    task = Task.query.get(id)
    db.session.delete(task)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
