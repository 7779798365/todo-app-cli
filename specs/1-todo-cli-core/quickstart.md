# Quickstart for Todo CLI

This guide explains how to use the core commands of the Todo CLI.

## Adding a Task
To add a new task, use the `add` command followed by a description of the task.

**Command:**
```bash
python -m src.todo.main add "My first task"
```

**Output:**
```
Task added with ID: 1
```

## Listing Tasks
To see all your current tasks, use the `list` command.

**Command:**
```bash
python -m src.todo.main list
```

**Output:**
```
ID | Description      | Status
---|------------------|---------
1  | My first task    | Active
```

## Deleting a Task
To remove a task, use the `delete` command followed by the ID of the task you want to remove.

**Command:**
```bash
python -m src.todo.main delete 1
```

**Output:**
```
Task with ID 1 deleted.
```
