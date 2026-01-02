# Data Model for Todo CLI

## `Todo` Dataclass

The core data entity for this application is the `Todo` item. It will be implemented as a Python `dataclass`.

**File:** `src/todo/models.py`

```python
from dataclasses import dataclass

@dataclass
class Todo:
    """Represents a single task in the to-do list."""
    id: int
    description: str
    completed: bool = False
```

### Fields
- **id (`int`)**: A unique, auto-incrementing identifier for the task.
- **description (`str`)**: The text content of the task.
- **completed (`bool`)**: The status of the task. Defaults to `False`. This is not used in Phase 1 but is included for future extension.

### In-Memory Storage
A global or encapsulated list will be used to store `Todo` objects for the application's runtime.

**File:** `src/todo/core.py`
```python
# This list will hold all the Todo objects during the application's life.
# It will be managed by the functions in this module.
_todos: list[Todo] = []
```
