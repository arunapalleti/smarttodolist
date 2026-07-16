import uuid
import datetime
from utils.database import load_json, save_json

TASKS_DB = "database/tasks.json"
HISTORY_DB = "database/history.json"

def get_user_tasks(username: str) -> list:
    """
    Retrieves all active tasks for a specific user.
    """
    tasks = load_json(TASKS_DB)
    return [t for t in tasks if t.get("username") == username]

def add_task(username: str, title: str, description: str, category: str, priority: str, due_date: datetime.date) -> tuple[bool, str]:
    """
    Validates and adds a new task to tasks.json.
    """
    title = title.strip()
    description = description.strip()
    category = category.strip()

    if not title:
        return False, "Task title cannot be empty."
    if not category:
        return False, "Please specify a category (e.g., Work, Personal)."

    tasks = load_json(TASKS_DB)

    new_task = {
        "id": uuid.uuid4().hex,
        "username": username,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority, # "Low", "Medium", "High"
        "due_date": due_date.isoformat(), # "YYYY-MM-DD"
        "status": "Pending",
        "created_at": datetime.datetime.now().isoformat(),
        "completed_at": None
    }

    tasks.append(new_task)
    if save_json(TASKS_DB, tasks):
        return True, "Task added successfully!"
    return False, "Failed to save the task to database."

def update_task(username: str, task_id: str, title: str, description: str, category: str, priority: str, due_date: datetime.date, status: str) -> tuple[bool, str]:
    """
    Updates an existing task's details.
    """
    title = title.strip()
    description = description.strip()
    category = category.strip()

    if not title:
        return False, "Task title cannot be empty."
    if not category:
        return False, "Category cannot be empty."

    tasks = load_json(TASKS_DB)
    task_found = False

    for t in tasks:
        if t.get("id") == task_id and t.get("username") == username:
            t["title"] = title
            t["description"] = description
            t["category"] = category
            t["priority"] = priority
            t["due_date"] = due_date.isoformat()
            
            # If status transitioned to Completed, set completed_at timestamp
            old_status = t.get("status")
            t["status"] = status
            if status == "Completed" and old_status == "Pending":
                t["completed_at"] = datetime.datetime.now().isoformat()
            elif status == "Pending":
                t["completed_at"] = None
                
            task_found = True
            break

    if not task_found:
        return False, "Task not found."

    if save_json(TASKS_DB, tasks):
        return True, "Task updated successfully!"
    return False, "Failed to save task updates."

def complete_task(username: str, task_id: str) -> tuple[bool, str]:
    """
    Toggles/sets a task's status as Completed.
    """
    tasks = load_json(TASKS_DB)
    task_found = False

    for t in tasks:
        if t.get("id") == task_id and t.get("username") == username:
            t["status"] = "Completed"
            t["completed_at"] = datetime.datetime.now().isoformat()
            task_found = True
            break

    if not task_found:
        return False, "Task not found."

    if save_json(TASKS_DB, tasks):
        return True, "Task marked as completed!"
    return False, "Failed to update task status."

def soft_delete_task(username: str, task_id: str) -> tuple[bool, str]:
    """
    Removes a task from active tasks.json and moves it into history.json.
    """
    tasks = load_json(TASKS_DB)
    target_task = None

    # Filter out the task to be deleted
    remaining_tasks = []
    for t in tasks:
        if t.get("id") == task_id and t.get("username") == username:
            target_task = t
        else:
            remaining_tasks.append(t)

    if not target_task:
        return False, "Task not found."

    # Save active tasks first
    if not save_json(TASKS_DB, remaining_tasks):
        return False, "Failed to remove task from active database."

    # Add deleted timestamp and move to history.json
    history = load_json(HISTORY_DB)
    target_task["deleted_at"] = datetime.datetime.now().isoformat()
    history.append(target_task)

    if save_json(HISTORY_DB, history):
        return True, "Task moved to History (Recycle Bin)."
    
    # Rollback: If saving to history fails, try to add task back to tasks
    save_json(TASKS_DB, tasks)
    return False, "Failed to archive task to history database."
