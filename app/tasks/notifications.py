import time
from app.core.celery_app import celery_app

@celery_app.task(name="app.tasks.send_task_created_notification")
def send_task_created_notification(task_id: int, email: str, title: str) -> dict:
    time.sleep(0.1)
    print(f"[NOTIFY] {email}: создана задача #{task_id} — «{title}»")
    return {"status": "sent", "task_id": task_id}