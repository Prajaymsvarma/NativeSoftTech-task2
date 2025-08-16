import argparse
import json
import os

TODO_FILE = 'todo_data.json'

def load_tasks():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TODO_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    task_id = 1 if not tasks else max(t['id'] for t in tasks) + 1
    tasks.append({'id': task_id, 'description': description})
    save_tasks(tasks)
    print(f'Task added with ID {task_id}')

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print('No tasks found.')
        return
    print("To-Do List:")
    for t in tasks:
        print(f"{t['id']}: {t['description']}")

def remove_task(task_id):
    tasks = load_tasks()
    filtered = [t for t in tasks if t['id'] != task_id]
    if len(filtered) == len(tasks):
        print(f"No task found with ID {task_id}")
    else:
        save_tasks(filtered)
        print(f"Task {task_id} removed.")

def update_task(task_id, description):
    tasks = load_tasks()
    for t in tasks:
        if t['id'] == task_id:
            t['description'] = description
            save_tasks(tasks)
            print(f"Task {task_id} updated.")
            return
    print(f"No task found with ID {task_id}")

def main():
    parser = argparse.ArgumentParser(description="Simple CLI To-Do List Manager")
    subparsers = parser.add_subparsers(dest='command')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', type=str, help='Task description')

    # List command
    subparsers.add_parser('list', help='List all tasks')

    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove a task by ID')
    remove_parser.add_argument('task_id', type=int, help='ID of the task to remove')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task description by ID')
    update_parser.add_argument('task_id', type=int, help='ID of the task to update')
    update_parser.add_argument('description', type=str, help='New task description')

    args = parser.parse_args()

    if args.command == 'add':
        add_task(args.description)
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'remove':
        remove_task(args.task_id)
    elif args.command == 'update':
        update_task(args.task_id, args.description)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
