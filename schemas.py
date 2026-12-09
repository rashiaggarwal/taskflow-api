from pydantic import BaseModel, Field;

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str|None =None
    priority: int = Field(default=1, ge=1, le=5)
    done:bool = False
    tags: list[str] = []

class Task(TaskCreate):
    id: int

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = None
    priority: int | None = Field(default=None, ge=1, le=5)
    done: bool | None = None

class TaskStats(BaseModel):
    total:int = 0
    pending: int = 0
    done: int = 0
