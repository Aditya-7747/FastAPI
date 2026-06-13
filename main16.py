from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    title: str
    completed: bool = False

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo added", "data": todo}

@app.delete("/todos/{index}")
def delete_todo(index: int):
   for todo in todos:
    if 0 <= index < len(todos):
        return todos.pop(index)
    return {"error": "Todo not found"}