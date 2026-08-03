"""
Validation utilities for SmartCampus AI.
Provides input validation for registration, forms, and data updates.
"""

import re
from typing import Tuple, Dict, Any, List, Optional

class Validator:
    """Input validation and sanitization class."""

    EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    PHONE_REGEX = re.compile(r'^\+?[0-9]{10,15}$')
    STUDENT_ID_REGEX = re.compile(r'^[a-zA-Z0-9\-_]{3,20}$')

    @classmethod
    def validate_email(cls, email: str) -> Tuple[bool, str]:
        """Validates email format."""
        if not email or not email.strip():
            return False, "Email address is required."
        email = email.strip()
        if not cls.EMAIL_REGEX.match(email):
            return False, "Invalid email address format (e.g., student@campus.edu)."
        return True, ""

    @classmethod
    def validate_phone(cls, phone: str) -> Tuple[bool, str]:
        """Validates phone number format."""
        if not phone or not phone.strip():
            return False, "Phone number is required."
        clean_phone = phone.strip().replace(" ", "").replace("-", "")
        if not cls.PHONE_REGEX.match(clean_phone):
            return False, "Phone number must contain 10-15 digits (optional '+' prefix)."
        return True, ""

    @classmethod
    def validate_student_id(cls, student_id: str) -> Tuple[bool, str]:
        """Validates Student ID format."""
        if not student_id or not student_id.strip():
            return False, "Student/Staff ID is required."
        sid = student_id.strip()
        if not cls.STUDENT_ID_REGEX.match(sid):
            return False, "Student ID must be 3-20 alphanumeric characters."
        return True, ""

    @classmethod
    def validate_password(cls, password: str, confirm_password: Optional[str] = None) -> Tuple[bool, str]:
        """
        Validates password strength and match with confirmation.
        Criteria:
        - At least 8 characters
        - Contains at least 1 digit
        - Contains at least 1 uppercase letter
        """
        if not password:
            return False, "Password is required."
        
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."
        
        if not re.search(r'\d', password):
            return False, "Password must contain at least one digit (0-9)."
        
        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter (A-Z)."
        
        if confirm_password is not None and password != confirm_password:
            return False, "Passwords do not match."
        
        return True, ""

    @classmethod
    def validate_registration_data(
        cls, 
        data: Dict[str, Any], 
        existing_users: List[Dict[str, Any]]
    ) -> Tuple[bool, str]:
        """
        Validates full user registration data including uniqueness check.
        """
        # Validate Full Name
        full_name = data.get("full_name", "").strip()
        if not full_name or len(full_name) < 2:
            return False, "Full Name must be at least 2 characters."

        # Validate Student ID
        student_id = data.get("student_id", "").strip()
        valid, msg = cls.validate_student_id(student_id)
        if not valid:
            return False, msg

        # Check duplicate Student ID
        for u in existing_users:
            if u.get("student_id", "").lower() == student_id.lower():
                return False, f"Student ID '{student_id}' is already registered. Try logging in."

        # Validate Email
        email = data.get("email", "").strip()
        valid, msg = cls.validate_email(email)
        if not valid:
            return False, msg

        # Check duplicate Email
        for u in existing_users:
            if u.get("email", "").lower() == email.lower():
                return False, f"Email '{email}' is already registered. Try logging in."

        # Validate Phone
        valid, msg = cls.validate_phone(data.get("phone", ""))
        if not valid:
            return False, msg

        # Validate Department
        if not data.get("department"):
            return False, "Please select a Department."

        # Validate Password
        valid, msg = cls.validate_password(
            data.get("password", ""), 
            data.get("confirm_password")
        )
        if not valid:
            return False, msg

        return True, "Validation successful."
