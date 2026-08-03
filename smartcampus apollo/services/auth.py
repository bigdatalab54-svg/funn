"""
Authentication Service for SmartCampus AI.
Handles user registration, login verification, password hashing, and user profile management.
"""

from typing import Tuple, Dict, Any, Optional
from services.database import JSONDatabase
from utils.security import SecurityManager
from utils.validators import Validator

# Seed users if database is empty
DEFAULT_USERS = [
    {
        "id": "user-admin-001",
        "student_id": "ADM001",
        "full_name": "Dr. Sarah Jenkins",
        "email": "admin@campus.edu",
        "phone": "+19876543210",
        "department": "Computer Science & AI",
        "year": "Faculty",
        "role": "Admin",
        "password": SecurityManager.hash_password("Admin@123"),
        "created_at": "2026-01-01T08:00:00"
    },
    {
        "id": "user-student-001",
        "student_id": "STU202601",
        "full_name": "Alex Mercer",
        "email": "alex@campus.edu",
        "phone": "+19876543211",
        "department": "Computer Science & AI",
        "year": "3rd Year",
        "role": "Student",
        "password": SecurityManager.hash_password("Student@123"),
        "created_at": "2026-01-15T09:30:00"
    }
]

class AuthService:
    """Manages user authentication and account actions."""

    def __init__(self):
        self.db = JSONDatabase("users.json", default_data=DEFAULT_USERS)

    def login(self, identifier: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Authenticates user by Student ID or Email and password.
        
        Returns:
            Tuple of (success, message, user_dict_or_None)
        """
        if not identifier or not identifier.strip():
            return False, "Please enter your Student ID or Email.", None
        
        if not password:
            return False, "Please enter your password.", None

        identifier = identifier.strip().lower()
        users = self.db.load()

        target_user = None
        for u in users:
            if u.get("email", "").lower() == identifier or u.get("student_id", "").lower() == identifier:
                target_user = u
                break

        if not target_user:
            return False, "You don't have an account. Create one.", None

        # Verify password
        if SecurityManager.verify_password(password, target_user.get("password", "")):
            return True, "Login successful!", target_user
        else:
            return False, "Incorrect password. Please try again.", None

    def register(self, user_data: Dict[str, Any]) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Registers a new user after validation.
        
        Returns:
            Tuple of (success, message, user_dict_or_None)
        """
        existing_users = self.db.load()

        # Validate registration data
        valid, msg = Validator.validate_registration_data(user_data, existing_users)
        if not valid:
            return False, msg, None

        # Prepare new user record
        raw_password = user_data.get("password")
        hashed_pwd = SecurityManager.hash_password(raw_password)

        new_user = {
            "student_id": user_data["student_id"].strip(),
            "full_name": user_data["full_name"].strip(),
            "email": user_data["email"].strip(),
            "phone": user_data["phone"].strip(),
            "department": user_data["department"],
            "year": user_data.get("year", "1st Year"),
            "role": user_data.get("role", "Student"),
            "password": hashed_pwd
        }

        created_record = self.db.insert(new_user)
        return True, "Account created successfully! Log in to continue.", created_record

    def update_profile(self, user_id: str, updates: Dict[str, Any]) -> Tuple[bool, str]:
        """Updates user profile details."""
        existing = self.db.find_by_id(user_id)
        if not existing:
            return False, "User account not found."

        # Cannot change student_id or email easily to preserve integrity
        allowed_updates = {}
        for key in ["full_name", "phone", "department", "year"]:
            if key in updates and updates[key]:
                allowed_updates[key] = updates[key]

        updated = self.db.update(user_id, allowed_updates)
        if updated:
            return True, "Profile details updated successfully."
        return False, "Failed to update profile details."

    def change_password(self, user_id: str, old_pwd: str, new_pwd: str, confirm_pwd: str) -> Tuple[bool, str]:
        """Changes password for an authenticated user."""
        user = self.db.find_by_id(user_id)
        if not user:
            return False, "User not found."

        if not SecurityManager.verify_password(old_pwd, user.get("password", "")):
            return False, "Current password is incorrect."

        valid, msg = Validator.validate_password(new_pwd, confirm_pwd)
        if not valid:
            return False, msg

        hashed = SecurityManager.hash_password(new_pwd)
        self.db.update(user_id, {"password": hashed})
        return True, "Password changed successfully."
