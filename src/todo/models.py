from dataclasses import dataclass

@dataclass
class Todo:
    """Represents a single task in the to-do list."""
    id: int
    description: str
    completed: bool = False
