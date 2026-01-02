from src.todo.models import Todo
from typing import List

# This list will hold all the Todo objects during the application's life.
_todos: List[Todo] = []
_next_id: int = 1

def add_task(description: str) -> Todo:
    """
    Adds a new task to the in-memory list.
    """
    global _next_id
    task = Todo(id=_next_id, description=description)
    _todos.append(task)
    _next_id += 1
    return task

def list_tasks() -> List[Todo]:
    """
    Returns the list of all tasks.
    """
    return _todos

def delete_task(task_id: int) -> bool:
    """
    Deletes a task by its ID.
    Returns True if the task was found and deleted, False otherwise.
    """
    global _todos
    task_to_delete = None
    for task in _todos:
        if task.id == task_id:
            task_to_delete = task
            break
    
    if task_to_delete:
        _todos.remove(task_to_delete)
        return True
    
    return False
