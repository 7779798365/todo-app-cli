import pytest
from src.todo import core
from src.todo.models import Todo

# Since core._todos is a global, we need to clear it for each test.
@pytest.fixture(autouse=True)
def clear_todos():
    # This is not ideal, but for this simple structure it's okay.
    # A better approach would be to have a class that manages the state.
    core._todos.clear()
    core._next_id = 1

def test_add_task():
    """
    Tests that add_task correctly adds a new task and returns it.
    """
    description = "Test adding a task"
    task = core.add_task(description)
    
    assert isinstance(task, Todo)
    assert task.id == 1
    assert task.description == description
    assert task.completed is False
    
    # Check that it was actually added to the list
    assert len(core._todos) == 1
    assert core._todos[0] is task

def test_list_tasks():
    """
    Tests that list_tasks returns the current list of tasks.
    """
    # Test with an empty list
    assert core.list_tasks() == []
    
    # Test with items in the list
    task1 = core.add_task("Task 1")
    task2 = core.add_task("Task 2")
    
    tasks = core.list_tasks()
    assert len(tasks) == 2
    assert tasks[0] is task1
    assert tasks[1] is task2

def test_delete_task():
    """
    Tests that delete_task correctly removes a task.
    """
    task1 = core.add_task("Task 1 to delete")
    task2 = core.add_task("Task 2 to keep")
    
    # Test deleting an existing task
    deleted = core.delete_task(task1.id)
    assert deleted is True
    tasks = core.list_tasks()
    assert len(tasks) == 1
    assert tasks[0] is task2
    
    # Test deleting a non-existent task
    deleted_again = core.delete_task(999)
    assert deleted_again is False
    assert len(core.list_tasks()) == 1
