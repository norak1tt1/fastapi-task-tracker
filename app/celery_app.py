import time
from celery import Celery
from app.config import settings

celery_app = Celery("worker", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery_app.task
def send_task_created_notification(username: str, task_title: str):
    time.sleep(3)  # Имитация отправки email/уведомления
    print(f"[CELERY NOTIFICATION] Пользователь {username} создал задачу: '{task_title}'")
    return f"Notification sent for {task_title}"
