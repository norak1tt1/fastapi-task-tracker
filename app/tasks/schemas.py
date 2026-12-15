from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    project_id: int

class TaskOut(BaseModel):
    id: int
    title: str
    is_done: bool
    project_id: int

    class Config:
        from_attributes = True
