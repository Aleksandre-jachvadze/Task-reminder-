import smtplib
from email.mime.text import MIMEText
from datetime import datetime
from database import Task, db
from config import EMAIL_SENDER, EMAIL_PASSWORD, SMTP_SERVER, SMTP_PORT

def send_email(to_email, subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = to_email

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        print(f"📧 Email sent to {to_email}")

def check_and_notify():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    tasks = Task.query.filter_by(notified=False).all()

    for task in tasks:
        if task.due_time <= now:
            send_email(
                task.email,
                f"⏰ Reminder: {task.title}",
                task.description or "No description"
            )
            task.notified = True
            db.session.commit()
