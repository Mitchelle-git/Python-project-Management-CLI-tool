# main.py
import argparse
from lib import load_data, save_data, User, Project, Task

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    # --- Add User ---
    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("--name", required=True)

    # --- Add Project ---
    add_project_parser = subparsers.add_parser("add-project", help="Add a project to a user")
    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)

    # --- Add Task ---
    add_task_parser = subparsers.add_parser("add-task", help="Add a task to a project")
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)

    args = parser.parse_args()
    data = load_data()  # Load data from JSON

    if args.command == "add-user":
        if args.name in data:
            print(f"User {args.name} already exists.")
        else:
            data[args.name] = {"projects": []}
            save_data(data)
            print(f"User {args.name} added.")

    elif args.command == "add-project":
        if args.user not in data:
            print(f"User {args.user} does not exist.")
        else:
            data[args.user]["projects"].append({
                "title": args.title,
                "tasks": []
            })
            save_data(data)
            print(f"Project '{args.title}' added to {args.user}.")

    elif args.command == "add-task":
        found = False
        for user_projects in data.values():
            for project in user_projects["projects"]:
                if project["title"] == args.project:
                    project["tasks"].append({
                        "title": args.title,
                        "completed": False
                    })
                    found = True
        if found:
            save_data(data)
            print(f"Task '{args.title}' added to project '{args.project}'.")
        else:
            print(f"Project '{args.project}' not found.")

if __name__ == "__main__":
    main()