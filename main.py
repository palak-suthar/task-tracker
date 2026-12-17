
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Task(BaseModel):
    id: int
    title: str
    status: str
    description: str

class TaskStatusUpdate(BaseModel):
    status: str

tasks = []

@app.get("/")
def home():
    return {"message": "Task Management API"}

@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return task

@app.get("/tasks")
def get_tasks(status: Optional[str] = None):
    if status is None:
        return tasks
    return [task for task in tasks if task.status == status]

@app.get("/tasks/{id}")
def get_task(id: int):
    for t in tasks:
        if t.id == id:
            return t
    raise HTTPException(404, "Task not found")

@app.patch("/tasks/{task_id}/status")
def update_task_status(task_id: int, status_update: TaskStatusUpdate):
    for task in tasks:
        if task.id == task_id:
            task.status = status_update.status
            return task
    raise HTTPException(404, "Task not found")









# @app.put("/tasks/{id}")
# def update_task(id: int, task: Task):
#     for i, t in enumerate(tasks):
#         if t.id == id:
#             tasks[i] = task
#             return task
#     raise HTTPException(404, "Task not found")

# @app.delete("/tasks/{id}")
# def delete_task(id: int):
#     for t in tasks:
#         if t.id == id:
#             tasks.remove(t)
#             return {"message": "Task deleted"}
#     raise HTTPException(404, "Task not found")
