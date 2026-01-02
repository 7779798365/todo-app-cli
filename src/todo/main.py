import argparse
import sys
from src.todo import core

def main():
    """Main function for the Todo CLI."""
    parser = argparse.ArgumentParser(description="A simple command-line todo application.")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task.")
    add_parser.add_argument("description", type=str, help="The description of the task.")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks.")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task by its ID.")
    delete_parser.add_argument("id", type=int, help="The ID of the task to delete.")

    args = parser.parse_args()

    if args.command == "add":
        task = core.add_task(args.description)
        print(f"Task added with ID: {task.id}")
    
    elif args.command == "list":
        tasks = core.list_tasks()
        print("ID | Description      | Status")
        print("---|------------------|---------")
        for task in tasks:
            status = "Completed" if task.completed else "Active"
            print(f"{task.id:<2} | {task.description:<16} | {status}")

    elif args.command == "delete":
        if core.delete_task(args.id):
            print(f"Task with ID {args.id} deleted.")
        else:
            print(f"Error: Task with ID {args.id} not found.", file=sys.stderr)
            sys.exit(1)
            
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
