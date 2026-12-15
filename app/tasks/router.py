from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.tasks import schemas, service
from app.auth.service import get_current_user
from app.auth.models import User

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=schemas.TaskOut)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.create_task(db, task, current_user.username)

@router.get("/", response_model=List[schemas.TaskOut])
def read_tasks(db: Session = Depends(get_db)):
    return service.get_tasks(db)
