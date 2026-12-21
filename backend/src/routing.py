from schemas import (
    Todo,
    TodoCreate,
    TodoUpdate,
    Todos
)
from services import (
    _create_todo, 
    _update_todo,
    _delete_todo,
    _get_todos
)
from fastapi import FastAPI

app: FastAPI = FastAPI()

@app.get("/greeting")
def index():
    return {"message": "HELLO WORLD!"}

@app.post("/create-todo")
def create_todo(todo: TodoCreate) -> Todo:
    return _create_todo(todo)

@app.put("/update-todo")
def update_todo(todo: TodoUpdate) -> Todo:
    return _update_todo(todo)

@app.delete("/delete-todo/{todo_id}")
def delete_todo(todo_id: int) -> dict:
    success = _delete_todo(todo_id)

    if success:
        return {"message": "Deleted Todo successfully"}

    return {"message": f"Todo with id of {todo_id} doesnt exists"}  


@app.get("/todos")
def get_todos() -> Todos:
    return _get_todos()

