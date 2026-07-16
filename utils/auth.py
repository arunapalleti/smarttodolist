import re
import hashlib
from utils.database import load_json, save_json

USERS_DB = "database/users.json"

def hash_password(password: str, salt: str) -> str:
    """
    Hashes a password with a username-based salt using SHA256.
    """
    salted = password + salt
    return hashlib.sha256(salted.encode("utf-8")).hexdigest()

def validate_email(email: str) -> bool:
    """
    Validates email format using regex.
    """
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(email_regex, email))

def register_user(full_name: str, username: str, email: str, password: str, confirm_password: str) -> tuple[bool, str]:
    """
    Validates user input and registers a new user.
    Returns (success_boolean, message_string).
    """
    full_name = full_name.strip()
    username = username.strip()
    email = email.strip()

    if not full_name or not username or not email or not password:
        return False, "All fields are required."

    if len(password) < 8:
        return False, "Password must be at least 8 characters long."

    if password != confirm_password:
        return False, "Passwords do not match."

    if not validate_email(email):
        return False, "Please enter a valid email address (e.g., user@example.com)."

    users = load_json(USERS_DB)

    # Check for unique username (case-insensitive)
    if any(u["username"].lower() == username.lower() for u in users):
        return False, "Username is already taken."

    # Check for unique email (case-insensitive)
    if any(u["email"].lower() == email.lower() for u in users):
        return False, "Email is already registered."

    # Hash the password using username as salt
    pwd_hash = hash_password(password, username)

    new_user = {
        "full_name": full_name,
        "username": username,
        "email": email,
        "password_hash": pwd_hash,
        "restore_count": 0
    }

    users.append(new_user)
    if save_json(USERS_DB, users):
        return True, "Registration successful! You can now log in."
    else:
        return False, "Failed to write user to database. Please try again."

def login_user(username_or_email: str, password: str) -> tuple[bool, str, dict]:
    """
    Verifies user login using either username or email.
    Returns (success_boolean, message_string, user_data_dict).
    """
    username_or_email = username_or_email.strip()
    if not username_or_email or not password:
        return False, "Please fill in all fields.", {}

    users = load_json(USERS_DB)

    for u in users:
        # Check username or email matching (case-insensitive)
        match_username = u["username"].lower() == username_or_email.lower()
        match_email = u["email"].lower() == username_or_email.lower()

        if match_username or match_email:
            # Rehash with matching user's exact username
            pwd_hash = hash_password(password, u["username"])
            if u["password_hash"] == pwd_hash:
                return True, "Login successful!", u
            else:
                return False, "Incorrect password. Please try again.", {}

    return False, "Account not found. Please register first.", {}
