from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    user_id: int

class TaskOut(BaseModel):
    id: int
    title: str
    user_id: int
    class Config:
        from_attributes = True