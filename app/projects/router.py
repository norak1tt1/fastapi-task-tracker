from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.projects import schemas, service
from app.auth.service import get_current_user, require_admin
from app.auth.models import User

router = APIRouter(prefix="/projects", tags=["Projects"])

@router.post("/", response_model=schemas.ProjectOut)
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.create_project(db, project, current_user.id)

@router.get("/", response_model=List[schemas.ProjectOut])
def read_projects(db: Session = Depends(get_db)):
    return service.get_projects(db)

@router.delete("/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    deleted = service.delete_project(db, project_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Проект не найден")
    return {"status": "deleted", "project_id": project_id}
