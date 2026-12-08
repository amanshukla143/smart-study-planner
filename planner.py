import json
import os
from datetime import datetime

DATA_FILE = "study_tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(DATA_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(subject, topic, priority="Medium"):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "subject": subject,
        "topic": topic,
        "priority": priority,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"\n[Added] {subject} - {topic} ({priority} Priority)")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("\nNo study tasks found. Add your first module!")
        return
    print("\n--- Your Study Roadmap ---")
    for t in tasks:
        print(f"{t['id']}. [{t['status']}] {t['subject']}: {t['topic']} (Priority: {t['priority']})")

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["status"] = "Completed"
            save_tasks(tasks)
            print(f"\n[Done] Marked task #{task_id} as Completed!")
            return
    print("\nTask ID not found.")

def main():
    while True:
        print("\n=== Smart Study & Lab Tracker ===")
        print("1. Add Study Module")
        print("2. View All Modules")
        print("3. Mark Module Completed")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            sub = input("Subject (e.g., Python, Electronics, Cloud): ")
            top = input("Topic name: ")
            prio = input("Priority (High/Medium/Low): ") or "Medium"
            add_task(sub, top, prio)
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            try:
                tid = int(input("Enter Task ID to complete: "))
                complete_task(tid)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Keep learning! Goodbye.")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
