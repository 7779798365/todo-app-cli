import subprocess

def run_cli(command):
    """Helper function to run the CLI command and capture output."""
    full_command = ["python", "-m", "src.todo.main"] + command.split()
    return subprocess.run(full_command, capture_output=True, text=True)

def test_cli_add_list_delete_cycle():
    """
    Tests the full user cycle of adding, listing, deleting, and listing again.
    """
    # 1. Start with an empty list
    result = run_cli("list")
    assert result.returncode == 0
    assert "ID | Description | Status" in result.stdout
    # Check that no tasks are listed (header is 1 line, separator is 1 line)
    assert len(result.stdout.strip().split('\n')) == 2 

    # 2. Add a task
    result = run_cli('add "My first CLI task"')
    assert result.returncode == 0
    assert "Task added with ID: 1" in result.stdout

    # 3. Add another task
    result = run_cli('add "My second CLI task"')
    assert result.returncode == 0
    assert "Task added with ID: 2" in result.stdout

    # 4. List tasks to see both
    result = run_cli("list")
    assert result.returncode == 0
    assert "My first CLI task" in result.stdout
    assert "My second CLI task" in result.stdout

    # 5. Delete the first task
    result = run_cli("delete 1")
    assert result.returncode == 0
    assert "Task with ID 1 deleted." in result.stdout

    # 6. List tasks again to see only the second one
    result = run_cli("list")
    assert result.returncode == 0
    assert "My first CLI task" not in result.stdout
    assert "My second CLI task" in result.stdout
    
def test_cli_invalid_commands():
    """
    Tests that the CLI handles invalid commands and arguments gracefully.
    """
    # Test deleting a non-existent task
    result = run_cli("delete 999")
    assert result.returncode != 0
    assert "Error: Task with ID 999 not found." in result.stderr

    # Test adding a task with no description
    result = run_cli("add")
    assert result.returncode != 0
    # argparse should produce a usage error
    assert "usage:" in result.stderr.lower()

    # Test deleting with a non-integer ID
    result = run_cli("delete abc")
    assert result.returncode != 0
    assert "usage:" in result.stderr.lower()
    assert "invalid int value" in result.stderr
