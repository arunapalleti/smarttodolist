import os
import json
import threading

# Global lock to synchronize JSON file access across threads
_db_lock = threading.Lock()

def load_json(filepath: str) -> list:
    """
    Safely reads data from a JSON database file under a thread lock.
    If the file does not exist, it initializes it with an empty list [].
    """
    if not os.path.exists(filepath):
        # Initialize file if it doesn't exist
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with _db_lock:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump([], f)
        return []

    with _db_lock:
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except (json.JSONDecodeError, IOError):
            # Return empty list in case of corruption or read error
            return []

def save_json(filepath: str, data: list) -> bool:
    """
    Safely writes data to a JSON database file under a thread lock.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with _db_lock:
        try:
            # Write to a temporary file first, then replace for atomic-like security
            temp_filepath = filepath + ".tmp"
            with open(temp_filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            if os.path.exists(filepath):
                os.remove(filepath)
            os.rename(temp_filepath, filepath)
            return True
        except IOError:
            if os.path.exists(temp_filepath):
                try:
                    os.remove(temp_filepath)
                except Exception:
                    pass
            return False
