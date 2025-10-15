from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    due_time = db.Column(db.String(50), nullable=False)  # YYYY-MM-DD HH:MM
    email = db.Column(db.String(100), nullable=False)
    notified = db.Column(db.Boolean, default=False)
