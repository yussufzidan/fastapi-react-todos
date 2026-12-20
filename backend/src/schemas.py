from pydantic import BaseModel
from typing import List

class Todo(BaseModel):
    id: int
    title: str
    description: str
    # 0:todo | 1:in-progress | 2:completed/finished
    status: int

class Todos(BaseModel):
    todos: List[Todo]

class TodoCreate(BaseModel):
    title: str
    description: str

class TodoUpdate(BaseModel):
    title: str
    description: str
    status: int

class TodoDelete(BaseModel):
    id: int
