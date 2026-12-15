from sqlalchemy.orm import Session
from app.tasks import models, schemas
from app.celery_app import send_task_created_notification

def create_task(db: Session, task: schemas.TaskCreate, username: str):
    db_task = models.Task(title=task.title, project_id=task.project_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    send_task_created_notification.delay(username, db_task.title)
    return db_task

def get_tasks(db: Session):
    return db.query(models.Task).all()
