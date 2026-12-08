from pydantic import BaseModel, Field;

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str|None =None
    priority: int = Field(default=1, ge=1, le=5)
    done:bool = False
    tags: list[str] = []

class Task(TaskCreate):
    id: int