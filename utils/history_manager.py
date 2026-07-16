from utils.database import load_json, save_json

TASKS_DB = "database/tasks.json"
HISTORY_DB = "database/history.json"
USERS_DB = "database/users.json"

def get_user_history(username: str) -> list:
    """
    Retrieves all soft-deleted tasks for a specific user.
    """
    history = load_json(HISTORY_DB)
    return [t for t in history if t.get("username") == username]

def restore_task(username: str, task_id: str) -> tuple[bool, str]:
    """
    Moves a task from history.json back to active tasks.json.
    Increments the user's restore_count in users.json.
    """
    history = load_json(HISTORY_DB)
    target_task = None

    # Remove the task from history
    remaining_history = []
    for t in history:
        if t.get("id") == task_id and t.get("username") == username:
            target_task = t
        else:
            remaining_history.append(t)

    if not target_task:
        return False, "Task not found in History."

    # Save history database first
    if not save_json(HISTORY_DB, remaining_history):
        return False, "Failed to remove task from history database."

    # Strip the deleted_at key
    if "deleted_at" in target_task:
        del target_task["deleted_at"]

    # Append to active tasks
    tasks = load_json(TASKS_DB)
    tasks.append(target_task)

    if save_json(TASKS_DB, tasks):
        # Successfully restored. Increment restore_count in users.json
        users = load_json(USERS_DB)
        for u in users:
            if u.get("username") == username:
                u["restore_count"] = u.get("restore_count", 0) + 1
                break
        save_json(USERS_DB, users)
        return True, "Task restored successfully to Dashboard!"

    # Rollback: Put back in history if adding to tasks fails
    save_json(HISTORY_DB, history)
    return False, "Failed to restore task to active database."

def permanent_delete_task(username: str, task_id: str) -> tuple[bool, str]:
    """
    Permanently deletes a task from history.json.
    """
    history = load_json(HISTORY_DB)
    target_found = False

    remaining_history = []
    for t in history:
        if t.get("id") == task_id and t.get("username") == username:
            target_found = True
        else:
            remaining_history.append(t)

    if not target_found:
        return False, "Task not found in History."

    if save_json(HISTORY_DB, remaining_history):
        return True, "Task permanently deleted from database."
    return False, "Failed to delete task from history database."
