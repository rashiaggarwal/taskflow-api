from fastapi import FastAPI, HTTPException;
from schemas import TaskCreate, Task, TaskUpdate, TaskStats;

app = FastAPI(title = "Taskflow API")

# Temporary fake data. A real database comes on Day 4.
tasks: list[Task] = [
    Task(id=1, title="Learn FastAPI", priority=3),
    Task(id=2, title="Write notes", priority=1, done=True),
    Task(id=3, title="Push to GitHub", priority=2),
]

next_id = 4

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

def find_task(task_id: int) -> Task:
    for t in task:
        if t.id==task_id:
            return t
    raise HTTPException(status_code = 404, detail="Task not found")

@app.post("/task", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    global next_id
    new_task = Task(id=next_id, **payload.model_dump())
    next_id += 1
    tasks.append(new_task)
    return new_task

@app.get("/tasks", response_model=list[Task])
def list_tasks(done:bool|None=None, min_priority:int=1):
    result = [t for t in tasks if t.priority>=min_priority]
    if done is not None:
        result = [t for t in result if t.done == done]
    return result

@app.get("/tasks/stats", response_model = TaskStats)
def get_task_stats() -> TaskStats:
    task_count = len(tasks)
    done = 0
    pending = 0
    for t in tasks:
        if t.done is not None and t.done == True:
            done += 1
        else:
            pending += 1
    return {"total": task_count, "done": done, "pending": pending}

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    return find_task(task_id)

@app.patch("/tasks/{task_id}", response_model = Task)
def replace_task(task_id: int, changes: TaskUpdate):
    task = find_task(task_id)
    updated = task.model_copy(update=changes.model_dump(exclude_unset=True))
    tasks[tasks.index(task)]= updated
    return updated

@app.put("/tasks/{task_id}", response_model=Task)
def replace_task(task_id: int, payload: TaskCreate):
    task = find_task(task_id)
    new_task = Task(id=task.id, **payload.model_dump())
    tasks[tasks.index(task)] = new_task
    return new_task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    tasks.remove(find_task(task_id))
