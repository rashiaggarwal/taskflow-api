from fastapi import FastAPI, HTTPException;
from schemas import TaskCreate, Task;

app = FastAPI(title = "Taskflow API")

# Temporary fake data. A real database comes on Day 4.
SAMPLE = [
    Task(id=1, title="Learn FastAPI", priority=3),
    Task(id=2, title="Write notes", priority=1, done=True),
    Task(id=3, title="Push to GitHub", priority=2),
]

@app.get("/health")
def health() -> dict():
    return {"status": "ok"}

@app.get("/greet/{name}")
def greet(name: str, shout: bool = False) -> dict:
    message = f"Hello, {name}!"
    return {"message": message.upper() if shout else message}

@app.get("/add")
def add(a: int, b: int) -> dict:
    return {"sum": a+b}

@app.post("/tasks", response_model = Task, status_code=201)
def create_task(task: TaskCreate) -> Task: 
    return Task(id= len(SAMPLE)+1, **task.model_dump())

@app.get('/tasks', response_model = list[Task])
def getTasks(done:bool|None = None, min_priority:int = 1, search: str|None = None)-> list[Task]:
    result = [t for t in SAMPLE if t.priority>=min_priority]
    if done is not None:
        result = [t for t in result if t.done == done]
    if search is not None:
        result = [t for t in result if search.lower() in t.title.lower()]
    return result

@app.get('/task/{id}', response_model = Task)
def getTaskById(id: int) -> Task:
    for t in SAMPLE:
        if t.id == id:
            return t
    raise HTTPException(status_code = 404, detail = 'Task Not Found')
