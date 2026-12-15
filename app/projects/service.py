from sqlalchemy.orm import Session
from app.projects import models, schemas

def create_project(db: Session, project: schemas.ProjectCreate, user_id: int):
    db_project = models.Project(title=project.title, owner_id=user_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def get_projects(db: Session):
    return db.query(models.Project).all()

def delete_project(db: Session, project_id: int):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if project:
        db.delete(project)
        db.commit()
    return project
