from fastapi import FastAPI;

app = FastAPI(title = "Taskflow API")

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