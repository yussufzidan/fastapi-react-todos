from db import connect_db
from schemas import (
    Todo,
    Todos,
    TodoCreate,
    TodoUpdate
  )
from typing import Tuple
from datetime import datetime

def _row_to_todo(raw: Tuple[int, datetime, str, str, int]) -> Todo:
    todo_id, todo_created_at, todo_title, todo_description, todo_status = raw 

    return Todo(
      id=todo_id,
      created_at=todo_created_at,
      title=todo_title,
      description=todo_description,
      status=todo_status
    )

def _create_todo(payload: TodoCreate) -> Todo:
    query: str = """
    INSERT INTO todos (title, description) 
    VALUES (%s, %s)
    RETURNING id, created_at, title, description, status
    """
    with connect_db() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (payload.title, payload.description))
            row = cur.fetchone()

        # conn.commit() is already handled in our 
        # connect_db() context manager via 
        # ... yeild db_connection
        # ... db_connection.commit() <---
    return _row_to_todo(row)

def _update_todo(payload: TodoUpdate) -> Todo:
    query: str = """
    UPDATE todos SET
      title = %s,
      description = %s, 
      status = %s
    WHERE id = %s
    RETURNING id, created_at, title, description, status
    """
    with connect_db() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (payload.title, payload.description, payload.status, payload.id))
            row = cur.fetchone()
    
    return _row_to_todo(row)

def _delete_todo(todo_id: int) -> bool:
    query: str = """
    DELETE FROM todos WHERE id = %s;
    """
    with connect_db() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (todo_id,))
            # cur.rowcount return 1 on successful delete
            # 0 on non existing itemm
            deleted: bool = cur.rowcount > 0 

    return deleted 

def _get_todos() -> Todos:
    query: str = """
    SElECT 
     id, 
     created_at,
     title,
     description,
     status 
    FROM todos 
    ORDER BY created_at DESC;
    """
    with connect_db() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            todo_items = [_row_to_todo(row_todo) for row_todo in cur.fetchall()]

    return Todos(todos=todo_items)
          
            
